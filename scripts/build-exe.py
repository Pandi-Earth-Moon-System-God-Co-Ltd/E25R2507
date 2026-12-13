#!/usr/bin/env python3
"""
GTL Infinity Industry — Standalone Windows Single-EXE Build Script (单文件 EXE 合包脚本)

Exports godot_gtl directly into a single standalone Windows executable
(with embedded PCK, no external .pck or launcher .bat needed):
    dist/GTL_InfinityIndustry_Win64.exe

Usage:
    python scripts/build-exe.py
    python scripts/build-exe.py --out dist/GTL_InfinityIndustry_Win64.exe
    python scripts/build-exe.py --skip-checks
"""

from __future__ import annotations

import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
GODOT_PROJECT = ROOT / "godot_gtl"
PRESET_NAME = "Windows Desktop"
DEFAULT_OUT = ROOT / "dist" / "GTL_InfinityIndustry_Win64.exe"


def log(msg: str) -> None:
    print(msg, flush=True)


def human_size(num_bytes: int) -> str:
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024.0 or unit == "GB":
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{num_bytes} B"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def find_godot_console(override: str | None = None) -> Path:
    if override:
        p = Path(override).resolve()
        if not p.is_file():
            raise FileNotFoundError(f"指定的 Godot 可执行文件不存在: {p}")
        return p
    for pattern in ("Godot_v4.8*_win64_console.exe", "Godot_v4.*_win64_console.exe", "Godot_v4.8*_win64.exe"):
        matches = sorted(ROOT.glob(pattern), reverse=True)
        if matches:
            return matches[0]
    raise FileNotFoundError(f"未在 {ROOT} 找到 Godot 4.8 可执行文件。")


def check_export_template() -> Path | None:
    appdata = os.environ.get("APPDATA")
    if not appdata:
        return None
    tpl_root = Path(appdata) / "Godot" / "export_templates"
    try:
        if not tpl_root.is_dir():
            return None
        for child in sorted(tpl_root.iterdir(), reverse=True):
            if child.is_dir() and child.name.startswith("4.8"):
                tpl = child / "windows_release_x86_64.exe"
                if tpl.is_file():
                    return tpl
    except OSError:
        return None
    return None


def run_cmd(cmd: list[str], label: str) -> None:
    log(f"[RUN] {label}")
    proc = subprocess.run(cmd, cwd=str(ROOT))
    if proc.returncode != 0:
        raise RuntimeError(f"{label} 失败（退出码 {proc.returncode}）")


def main() -> int:
    parser = argparse.ArgumentParser(description="GTL 无限工业 — 单文件 Windows EXE 合包脚本")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="输出 .exe 路径 (默认: dist/GTL_InfinityIndustry_Win64.exe)")
    parser.add_argument("--godot", default=None, help="手动指定 Godot Console 可执行文件路径")
    parser.add_argument("--skip-checks", action="store_true", help="跳过打包前数据与脚本自检")
    args = parser.parse_args()

    out_exe = Path(args.out).resolve()
    out_exe.parent.mkdir(parents=True, exist_ok=True)

    log("====================================================================")
    log("  GTL 无限工业 (GTL Infinity Industry) — 单文件 EXE 合包打包")
    log("====================================================================")

    godot_bin = find_godot_console(args.godot)
    log(f"[1/4] Godot 引擎 : {godot_bin.name}")

    tpl = check_export_template()
    if tpl is None:
        raise RuntimeError(
            "未检测到 Godot 4.8 Windows 导出模板 (windows_release_x86_64.exe)！\n"
            "请确认 Godot 编辑器的 Editor -> Manage Export Templates 已完成 4.8.rc1 模板下载安装后重试。"
        )
    log(f"[2/4] 导出模板   : {tpl}")

    if not args.skip_checks:
        log("[3/4] 正在执行打包前校验 (validate-godot & test-godot-max16) ...")
        val_py = ROOT / "scripts" / "validate-godot.py"
        test_py = ROOT / "scripts" / "test-godot-max16.py"
        if val_py.is_file():
            run_cmd([sys.executable, str(val_py)], "validate-godot.py")
        if test_py.is_file():
            run_cmd([sys.executable, str(test_py)], "test-godot-max16.py")
    else:
        log("[3/4] 已跳过前置校验 (--skip-checks)")

    if out_exe.exists():
        out_exe.unlink()

    log(f"[4/4] 正在合包导出单文件 EXE -> {out_exe} ...")
    run_cmd(
        [
            str(godot_bin),
            "--headless",
            "--path",
            str(GODOT_PROJECT),
            "--export-release",
            PRESET_NAME,
            str(out_exe),
        ],
        f'Godot --export-release "{PRESET_NAME}"',
    )

    if not out_exe.is_file() or out_exe.stat().st_size == 0:
        raise RuntimeError(f"导出未生成有效的 EXE 文件: {out_exe}")

    # Clean up any leftover sidecar .pck if embed_pck was somehow bypassed
    sidecar_pck = out_exe.with_suffix(".pck")
    if sidecar_pck.is_file():
        log(f"[WARN] 检测到伴随文件 {sidecar_pck.name}，请确认 export_presets.cfg 中 binary_format/embed_pck=true")

    size_str = human_size(out_exe.stat().st_size)
    digest = sha256_file(out_exe)

    log("")
    log("====================================================================")
    log("  合包完成！(Single-File EXE Built)")
    log("====================================================================")
    log(f"  输出文件 : {out_exe}")
    log(f"  文件大小 : {size_str}")
    log(f"  SHA-256  : {digest}")
    log("====================================================================")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        log(f"\n[ERROR] 合包失败: {exc}")
        raise SystemExit(1)
