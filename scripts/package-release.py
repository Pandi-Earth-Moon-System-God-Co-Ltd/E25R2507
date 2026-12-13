#!/usr/bin/env python3
"""
GTL Infinity Industry — One-Click Packaging & Release Script (合包 / 打包脚本)

Features:
  1. Pre-flight QA gate: runs validate-godot.py and test-godot-max16.py
  2. Clean GitHub source sync: syncs godot_gtl/ (no .godot/ cache) & key scripts
     into GTL-Infinity-Industry-GitHub/
  3. Dual-mode Windows packaging:
     - Single-file EXE export via Godot 4.8 headless --export-release (when
       Godot 4.8 export templates are installed)
     - Self-contained Portable Win64 bundle (.zip + runnable folder) that works
       out of the box WITHOUT needing Godot installed or export templates!
  4. Integrity verification (zipfile.testzip()) + SHA256SUMS.txt + BUILD_INFO.json

Usage:
  python scripts/package-release.py
  python scripts/package-release.py --mode portable
  python scripts/package-release.py --mode exe
  python scripts/package-release.py --mode all --version 1.2.1
  python scripts/package-release.py --skip-checks
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

# Ensure UTF-8 console output on Windows (avoids GBK UnicodeEncodeError)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
GODOT_PROJECT = ROOT / "godot_gtl"
GITHUB_REPO = ROOT / "GTL-Infinity-Industry-GitHub"
DEFAULT_VERSION = "1.2.1"
PRESET_NAME = "Windows Desktop"

QUICKSTART_TXT = """================================================================
  GTL 无限工业 (GTL Infinity Industry) v{version}
  格雷科技节点连线建厂模拟 · 中文 / 日本語 双语独立版
================================================================

【快速启动 / クイックスタート】
  - 中文用户：直接双击「启动GTL无限工业.bat」即可开始游玩（无需安装 Godot）。
  - 日本語環境：「GTL無限工業を起動.bat」をダブルクリックして起動できます。
  - 首次进入可在主界面右上角或游戏顶栏随时一键切换「中文 / 日本語」。

【基础操作 / 基本操作】
  - 鼠标左键拖拽 / WASD ：平移画布
  - 鼠标滚轮 / F        ：缩放视图 / 居中全览
  - F1 - F7 / 1 - 9     ：快速选择设备建造
  - 拖拽端口连线        ：连接矿脉、机器与中央仓库
  - C / X / Del         ：吸管克隆 / 拆除模式 / 删除选中
  - T / Q / I / J       ：科技树 / FTB任务书 / 中央仓库 / JEI配方查询
  - P / M / L           ：产能统计 / 小地图 / 自动整理布局
  - Tab / Space / Esc   ：折叠左侧面板 / 暂停模拟 / 主菜单

【存档位置 / セーブデータの保存先】
  Windows: %APPDATA%\\Godot\\app_userdata\\GTL 无限工业\\

【制作团队 / 開発チーム】
  京都コンピュータ学院 プロジェクト演習 2a（クラス R2E1）
  鄭 信恩 / 付 田 / 張 興城 / 康 靖驊 / 張 浩然
================================================================
"""


def log(msg: str) -> None:
    print(msg, flush=True)


def hr(title: str) -> None:
    log("")
    log("=" * 68)
    log(f"  {title}")
    log("=" * 68)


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


def run_step(cmd: list[str], cwd: Path, label: str) -> None:
    log(f"[RUN] {label}: {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=str(cwd))
    if proc.returncode != 0:
        raise RuntimeError(f"{label} 失败（退出码 {proc.returncode}）")


def find_godot_binaries(override: str | None = None) -> tuple[Path | None, Path | None]:
    """Return (gui_exe, console_exe)."""
    if override:
        p = Path(override).resolve()
        if not p.exists():
            raise FileNotFoundError(f"指定的 Godot 可执行文件不存在: {p}")
        if p.name.endswith("_console.exe"):
            gui = p.with_name(p.name.replace("_console.exe", ".exe"))
            return (gui if gui.exists() else None, p)
        console = p.with_name(p.stem + "_console.exe")
        return (p, console if console.exists() else p)

    gui_candidates = sorted(
        [p for p in ROOT.glob("Godot_v*_win64.exe") if not p.name.endswith("_console.exe")],
        reverse=True,
    )
    console_candidates = sorted(ROOT.glob("Godot_v*_win64_console.exe"), reverse=True)
    gui = gui_candidates[0] if gui_candidates else None
    console = console_candidates[0] if console_candidates else gui
    return gui, console


def detect_export_templates(custom_dir: str | None = None) -> Path | None:
    """Safely check whether Godot 4.8 Windows Desktop export templates exist."""
    candidates: list[Path] = []
    if custom_dir:
        candidates.append(Path(custom_dir))

    appdata = os.environ.get("APPDATA")
    if appdata:
        base = Path(appdata) / "Godot" / "export_templates"
        try:
            if base.is_dir():
                for child in sorted(base.iterdir(), reverse=True):
                    if child.is_dir() and child.name.startswith("4.8"):
                        candidates.append(child)
        except OSError:
            pass

    for d in candidates:
        try:
            if (d / "windows_release_x86_64.exe").is_file():
                return d
        except OSError:
            continue
    return None


def run_preflight_checks() -> None:
    hr("1/5 前置质检 (Pre-flight QA)")
    val_script = ROOT / "scripts" / "validate-godot.py"
    test_script = ROOT / "scripts" / "test-godot-max16.py"
    if val_script.is_file():
        run_step([sys.executable, str(val_script)], ROOT, "数据与DAG可达性校验 (validate-godot.py)")
    if test_script.is_file():
        run_step([sys.executable, str(test_script)], ROOT, "GDScript 4.x 安全与全阶段测试 (test-godot-max16.py)")
    log("[OK] 全部前置校验通过！")


def copy_clean_tree(src: Path, dst: Path, exclude_names: set[str]) -> int:
    """Copy directory tree while excluding specified file/folder names. Returns file count."""
    if dst.exists():
        shutil.rmtree(dst)
    copied = 0
    for root, dirs, files in os.walk(src):
        rel = Path(root).relative_to(src)
        dirs[:] = [d for d in dirs if d not in exclude_names]
        target_dir = dst / rel
        target_dir.mkdir(parents=True, exist_ok=True)
        for fname in files:
            if fname in exclude_names or fname.endswith((".pyc", ".pyo", ".tmp", ".log")):
                continue
            shutil.copy2(Path(root) / fname, target_dir / fname)
            copied += 1
    return copied


def sync_github_repo() -> None:
    hr("2/5 同步源码到 GitHub 仓库目录 (GTL-Infinity-Industry-GitHub)")
    if not GITHUB_REPO.is_dir():
        log("[SKIP] 未找到 GTL-Infinity-Industry-GitHub/，跳过同步。")
        return

    gh_godot = GITHUB_REPO / "godot_gtl"
    count = copy_clean_tree(
        GODOT_PROJECT,
        gh_godot,
        exclude_names={".godot", "__pycache__", "export_credentials.cfg", ".DS_Store", "Thumbs.db"},
    )
    log(f"[OK] 已同步 godot_gtl/ ({count} 个文件，已自动排除 .godot/ 缓存)")

    gh_scripts = GITHUB_REPO / "scripts"
    gh_scripts.mkdir(parents=True, exist_ok=True)
    sync_scripts = [
        "package-release.py",
        "validate-godot.py",
        "test-godot-max16.py",
        "export-godot-data.py",
        "gtl_stage0_stage1.py",
    ]
    for name in sync_scripts:
        src_s = ROOT / "scripts" / name
        if src_s.is_file():
            shutil.copy2(src_s, gh_scripts / name)
    log("[OK] 已同步核心构建与校验脚本到 GTL-Infinity-Industry-GitHub/scripts/")


def copy_release_docs(target_dir: Path, version: str) -> None:
    (target_dir / "操作说明_必读.txt").write_text(
        QUICKSTART_TXT.format(version=version), encoding="utf-8"
    )
    doc_candidates = [
        (GITHUB_REPO / "README.md", "README.md"),
        (GITHUB_REPO / "README_ja.md", "README_ja.md"),
        (GITHUB_REPO / "LICENSE", "LICENSE"),
    ]
    for src, dst_name in doc_candidates:
        if src.is_file():
            shutil.copy2(src, target_dir / dst_name)


def zip_directory(src_dir: Path, zip_path: Path) -> tuple[int, str]:
    """Zip src_dir so the archive has a single top-level folder matching src_dir.name."""
    if zip_path.exists():
        zip_path.unlink()
    file_count = 0
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for root, dirs, files in os.walk(src_dir):
            dirs.sort()
            files.sort()
            for fname in files:
                full_path = Path(root) / fname
                arcname = Path(src_dir.name) / full_path.relative_to(src_dir)
                zf.write(full_path, arcname.as_posix())
                file_count += 1

    # Verify archive integrity
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"压缩包校验失败，损坏条目: {bad}")

    digest = sha256_file(zip_path)
    return file_count, digest


def build_exe_release(
    console_exe: Path,
    out_dir: Path,
    version: str,
    make_zip: bool,
) -> dict:
    hr("3/5 导出单文件 Windows EXE (Godot --export-release)")
    stage_name = f"GTL_InfinityIndustry_v{version}_Win64_EXE"
    stage_dir = out_dir / stage_name
    if stage_dir.exists():
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True, exist_ok=True)

    exe_out = stage_dir / "GTL_InfinityIndustry_Win64.exe"
    run_step(
        [
            str(console_exe),
            "--headless",
            "--path",
            str(GODOT_PROJECT),
            "--export-release",
            PRESET_NAME,
            str(exe_out),
        ],
        ROOT,
        f"Godot 导出 '{PRESET_NAME}'",
    )

    if not exe_out.is_file() or exe_out.stat().st_size == 0:
        raise RuntimeError(f"单文件 EXE 未生成或为空: {exe_out}")

    copy_release_docs(stage_dir, version)
    result: dict = {
        "type": "win64_single_exe",
        "dir": str(stage_dir),
        "exe": str(exe_out),
        "exe_size_bytes": exe_out.stat().st_size,
        "exe_sha256": sha256_file(exe_out),
    }

    if make_zip:
        zip_path = out_dir / f"{stage_name}.zip"
        log(f"[ZIP] 正在压缩 {zip_path.name} ...")
        cnt, digest = zip_directory(stage_dir, zip_path)
        result["zip"] = str(zip_path)
        result["zip_files"] = cnt
        result["zip_size_bytes"] = zip_path.stat().st_size
        result["zip_sha256"] = digest
        log(f"[OK] {zip_path.name} ({human_size(zip_path.stat().st_size)}, {cnt} files, 校验通过)")

    return result


def build_portable_release(
    gui_exe: Path,
    out_dir: Path,
    version: str,
    make_zip: bool,
) -> dict:
    hr("4/5 打包免安装绿色便携版 (Win64 Portable Bundle)")
    stage_name = f"GTL_InfinityIndustry_v{version}_Win64_Portable"
    stage_dir = out_dir / stage_name
    if stage_dir.exists():
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True, exist_ok=True)

    # 1. Runtime binary inside runtime/ so root folder stays clean
    runtime_dir = stage_dir / "runtime"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    runtime_exe_name = gui_exe.name
    shutil.copy2(gui_exe, runtime_dir / runtime_exe_name)

    # 2. Copy godot_gtl/ cleanly
    target_project = stage_dir / "godot_gtl"
    copied = copy_clean_tree(
        GODOT_PROJECT,
        target_project,
        exclude_names={".godot", "__pycache__", "export_credentials.cfg", ".DS_Store", "Thumbs.db"},
    )

    # Include pre-imported .ctex cache (only ~1.2 MB) so first launch has 0 warnings & instant icons
    src_dot_godot = GODOT_PROJECT / ".godot"
    dst_dot_godot = target_project / ".godot"
    if src_dot_godot.is_dir():
        imported_src = src_dot_godot / "imported"
        if imported_src.is_dir():
            imported_cnt = copy_clean_tree(imported_src, dst_dot_godot / "imported", exclude_names=set())
            copied += imported_cnt
        for cache_file in ("uid_cache.bin", "global_script_class_cache.cfg", "scene_groups_cache.cfg", ".gdignore"):
            cf = src_dot_godot / cache_file
            if cf.is_file():
                dst_dot_godot.mkdir(parents=True, exist_ok=True)
                shutil.copy2(cf, dst_dot_godot / cache_file)
                copied += 1

    # 3. Create pure-ASCII-command launchers (works on ZH/JA/EN Windows locales without encoding bugs)
    launcher_body = (
        "@echo off\r\n"
        f'start "" "%~dp0runtime\\{runtime_exe_name}" --path "%~dp0godot_gtl"\r\n'
    )
    (stage_dir / "启动GTL无限工业.bat").write_bytes(launcher_body.encode("ascii"))
    (stage_dir / "GTL無限工業を起動.bat").write_bytes(launcher_body.encode("ascii"))

    # 4. Documentation
    copy_release_docs(stage_dir, version)

    log(f"[OK] 已整理便携运行目录: {stage_dir} (含 {copied} 个游戏资源文件)")
    result: dict = {
        "type": "win64_portable",
        "dir": str(stage_dir),
        "launcher_zh": str(stage_dir / "启动GTL无限工业.bat"),
        "launcher_ja": str(stage_dir / "GTL無限工業を起動.bat"),
        "project_files": copied,
    }

    if make_zip:
        zip_path = out_dir / f"{stage_name}.zip"
        log(f"[ZIP] 正在压缩 {zip_path.name} (含 Godot 运行时与全部资源) ...")
        cnt, digest = zip_directory(stage_dir, zip_path)
        result["zip"] = str(zip_path)
        result["zip_files"] = cnt
        result["zip_size_bytes"] = zip_path.stat().st_size
        result["zip_sha256"] = digest
        log(f"[OK] {zip_path.name} ({human_size(zip_path.stat().st_size)}, {cnt} files, 校验通过)")

    return result


def write_manifests(out_dir: Path, version: str, mode: str, artifacts: list[dict], templates_dir: Path | None) -> None:
    hr("5/5 生成校验清单 (SHA256SUMS.txt & BUILD_INFO.json)")
    checksum_lines: list[str] = []
    for item in artifacts:
        if "zip" in item:
            checksum_lines.append(f"{item['zip_sha256']}  {Path(item['zip']).name}")
        if "exe" in item:
            checksum_lines.append(f"{item['exe_sha256']}  {Path(item['exe']).parent.name}/{Path(item['exe']).name}")

    sums_path = out_dir / "SHA256SUMS.txt"
    sums_path.write_text("\n".join(checksum_lines) + ("\n" if checksum_lines else ""), encoding="utf-8")

    info = {
        "project": "GTL Infinity Industry (GTL 无限工业)",
        "version": version,
        "built_at": dt.datetime.now().isoformat(timespec="seconds"),
        "mode": mode,
        "export_templates_found": str(templates_dir) if templates_dir else None,
        "artifacts": artifacts,
    }
    info_path = out_dir / "BUILD_INFO.json"
    info_path.write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    log(f"[OK] 已写入 {sums_path}")
    log(f"[OK] 已写入 {info_path}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="GTL 无限工业一键合包 / 打包脚本 (Windows EXE + 绿色便携版)"
    )
    parser.add_argument("--version", default=DEFAULT_VERSION, help=f"发布版本号 (默认: {DEFAULT_VERSION})")
    parser.add_argument(
        "--mode",
        choices=("auto", "exe", "portable", "all"),
        default="auto",
        help="打包模式: auto(自动检测模板，无模板则出绿色便携包) | exe | portable | all",
    )
    parser.add_argument("--out", default=str(ROOT / "dist" / "release"), help="输出目录 (默认: dist/release)")
    parser.add_argument("--godot", default=None, help="手动指定 Godot 可执行文件路径")
    parser.add_argument("--templates-dir", default=None, help="手动指定 Godot 4.8 导出模板目录")
    parser.add_argument("--skip-checks", action="store_true", help="跳过 validate-godot 与 test-godot-max16")
    parser.add_argument("--no-sync-github", action="store_true", help="跳过同步到 GTL-Infinity-Industry-GitHub/")
    parser.add_argument("--no-zip", action="store_true", help="仅生成文件夹，不生成 .zip 压缩包")
    args = parser.parse_args()

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    log("╔══════════════════════════════════════════════════════════════════╗")
    log(f"║  GTL 无限工业 一键合包打包工具  v{args.version:<32}║")
    log("╚══════════════════════════════════════════════════════════════════╝")

    if not args.skip_checks:
        run_preflight_checks()
    else:
        log("[SKIP] 已跳过前置质检 (--skip-checks)")

    if not args.no_sync_github:
        sync_github_repo()
    else:
        log("[SKIP] 已跳过 GitHub 仓库同步 (--no-sync-github)")

    gui_exe, console_exe = find_godot_binaries(args.godot)
    templates_dir = detect_export_templates(args.templates_dir)
    log(f"[INFO] Godot GUI     : {gui_exe if gui_exe else '未找到'}")
    log(f"[INFO] Godot Console : {console_exe if console_exe else '未找到'}")
    log(f"[INFO] 导出模板 (4.8) : {templates_dir if templates_dir else '未检测到（将使用免安装绿色便携包模式）'}")

    artifacts: list[dict] = []
    want_exe = args.mode in ("exe", "all") or (args.mode == "auto" and templates_dir is not None)
    want_portable = args.mode in ("portable", "all") or args.mode == "auto"

    if want_exe:
        if not console_exe:
            raise RuntimeError("未找到 Godot_v4.8*_win64_console.exe，无法执行单文件导出。")
        if not templates_dir:
            raise RuntimeError(
                "当前未安装 Godot 4.8 Windows 导出模板，无法执行 --mode exe。\n"
                "请在 Godot 编辑器顶部菜单点击：Editor -> Manage Export Templates -> Download and Install，"
                "或改用 --mode portable 生成免安装绿色包。"
            )
        artifacts.append(build_exe_release(console_exe, out_dir, args.version, make_zip=not args.no_zip))
    else:
        hr("3/5 单文件 Windows EXE 导出 (已跳过)")
        log("[TIP] 未检测到本机 Godot 4.8 导出模板，已自动切换为「免安装绿色便携包」模式。")
        log("      如需导出单文件 .exe：打开 Godot 编辑器 -> Editor -> Manage Export Templates 下载 4.8.rc1 模板，")
        log("      之后再次双击「一键合包打包.bat」即可自动产出单文件 EXE！")

    if want_portable:
        if not gui_exe:
            raise RuntimeError("未找到 Godot_v4.8*_win64.exe，无法打包绿色便携版。")
        artifacts.append(build_portable_release(gui_exe, out_dir, args.version, make_zip=not args.no_zip))

    write_manifests(out_dir, args.version, args.mode, artifacts, templates_dir)

    hr("打包完成！(Packaging Complete)")
    for item in artifacts:
        if "zip" in item:
            p = Path(item["zip"])
            log(f"  [ZIP] {p}")
            log(f"        大小: {human_size(item['zip_size_bytes'])} | SHA-256: {item['zip_sha256'][:16]}...")
        log(f"  [DIR] {item['dir']}")
    log(f"  [SUM] {out_dir / 'SHA256SUMS.txt'}")
    log("")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        log(f"\n[ERROR] 打包中止: {exc}")
        raise SystemExit(1)
