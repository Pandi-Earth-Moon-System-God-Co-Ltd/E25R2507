# 贡献指南 (Contributing)

欢迎参与 **GTL 无限工业** 的开发、配方完善与体验优化。

## 开发流程

1. Fork 本仓库并创建功能分支：`git checkout -b feat/your-feature`
2. 在 `godot_gtl/` 中进行场景与 GDScript 修改，或在 `scripts/` 中更新配方与数据生成脚本。
3. 提交前必须通过以下全部校验：
   ```bash
   python scripts/validate-godot.py
   python scripts/test-godot-max16.py
   ```
4. 使用 Godot 4.8 无头启动确认无脚本解析错误：
   ```bash
   godot --headless --path godot_gtl --quit
   ```
5. 提交清晰的 Commit 信息并创建 Pull Request。

## 代码与素材规范

- **GDScript 4 安全性**：
  - 能源字段（`eut`、`eu_buf`、`last_flow` 等）必须使用 64 位 `float`，禁止对高阶 EU 字段使用 `int()` 强转以免在 MAX+16 档位溢出。
  - 避免对无类型 `Dictionary.get()` 或 `call()` 返回值使用 `:=` 隐式类型推断。
- **UI 布局规范**：
  - 全屏/填充容器统一使用 `set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)`。
  - 统一复用 `GTTheme` 配色与控件样式，确保 `1024×640` 至 `4K` 均无越界与遮挡。
- **素材合规**：仅使用开源合规贴图，严禁引入未经授权的第三方整合包资源。
