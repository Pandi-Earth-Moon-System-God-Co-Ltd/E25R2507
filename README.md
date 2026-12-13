# GTL 无限工业 (GTL Infinity Industry)

> 语言 / Language：**简体中文** | [日本語 (README_ja.md)](README_ja.md)

基于 **Godot 4.8** 开发的格雷科技节点连线建厂模拟游戏。完整涵盖 **ULV → MAX（15 阶主线）** 及可选 **MAX+1 → MAX+16 超限扩展** 共 31 档电压体系，结合节点蓝图连线、多方块结构配置、全量 JEI/EMI 配方查询、**中/日双语实时切换** 与确定性 5 Hz 工厂仿真引擎。

---

## 核心特性

- **全 31 阶工业内容体系**
  - **5,404** 种可玩物品与流体（动态灰度模板着色缓存，启动零卡顿）
  - **257** 台可建造机器、矿脉采掘源与终局巨构
  - **10,689** 条机器配方（支持编程电路 `#1–#32`、概率副产物与超频计算）
  - **23** 档电力高炉加热线圈（1,800K 白铜 → 360,000K 终焉大统一）
  - **37** 节点分支科技树、**25** 章 **299** 项可领奖任务书、**25** 项主线里程碑
- **确定性 5 Hz 节点连线仿真引擎 (`GTSim`)**
  - 四通道物理隔离管网：`item`（物品）、`fluid`（流体）、`steam`（蒸汽）、`eu`（电力）
  - IEEE 754 64 位浮点能源管网，原生支撑 `8 EU/t` 至 `36.89 EEU/t` 无溢出
  - 每端口轮询分流器、并行控制仓（1×–1024×）、无线电网、CWU/t 算力与超净室系统
  - 3 槽位本地持久化存档 + 离线挂机产能结算 + 剪贴板蓝图字符串导入导出 (`GTLBP1:`)
- **工业风无遮挡 UI 与物理导管渲染**
  - 独立工程制图主界面（继续工厂 / 空白新建 / 存档管理 / 示范蓝图 / 设置与键位）
  - 统一 `GTTheme` 枪灰/钢蓝/琥珀黄工业主题，全分辨率自适应（1024×640 至 4K 零越界、零重叠）
  - 60 FPS 平滑进度插值、物品导管真实图标运送、流体/蒸汽/高压电弧可视化、运行齿轮与粒子反馈

---

## 仓库目录结构

```text
GTL-Infinity-Industry-GitHub/
├── .github/                      # GitHub Issue / PR 模板
├── docs/                         # 完整项目文档与交付物
│   ├── proposal/                 # 游戏策划企划书
│   ├── changelog/                # 详细版本更新日志
│   ├── reports/
│   │   ├── weekly/               # 团队周报（第 01–03 周）
│   │   └── daily/                # 个人开发日报（程序 / 策划 / UI与渲染）
│   └── presentation/             # 项目答辩演讲 PPT (.pptx) 与演讲逐字稿
├── godot_gtl/                    # Godot 4.8 完整游戏源代码与资源
│   ├── assets/                   # UI 与物品/设备 64×64 图标贴图
│   ├── data/                     # gtl_max16.json 等数据目录
│   ├── scenes/                   # 主场景 main.tscn
│   ├── scripts/
│   │   ├── autoload/             # GTData / GTSfx / GTSim 单例
│   │   ├── ui/                   # GTTheme / MainMenu / MainHUD / MachineGUI / JEI / TechTree / Stats / Minimap
│   │   └── world/                # NodeCanvas 节点画布与渲染引擎
│   ├── export_presets.cfg        # Windows Desktop 导出预设
│   └── project.godot             # Godot 4.8 工程配置
├── scripts/                      # Python 数据构建、全图可达性校验与物理安全测试
├── CHANGELOG.md                  # 标准 GitHub Keep-a-Changelog 更新日志
├── CONTRIBUTING.md               # 贡献指南
└── LICENSE                       # MIT License
```

---

## 快速开始

### 环境要求

- **Godot Engine 4.8**（推荐 `Godot 4.8-rc1` 或更高 4.x 版本，`GL Compatibility` 渲染后端）
- **Python 3.10+** + `Pillow`（仅运行数据构建与校验脚本时需要）

### 运行游戏

1. 使用 Godot 4.8 打开 `godot_gtl/project.godot`。
2. 按 `F5` 启动，进入主界面：
   - 点击 **新建工厂** 从完全空白的工程画布开始规划；
   - 或点击 **示范蓝图** 一键体验 ULV–LV、MV–HV、LuV–UV 或 MAX+16 示范产线。

### 运行自动化校验与测试

在仓库根目录执行：

```bash
python scripts/validate-godot.py
python scripts/test-godot-max16.py
```

---

## 快捷键一览

| 快捷键 | 功能 |
|---|---|
| `WASD` / 右键拖拽 / 滚轮 | 平移画布 / 光标定点平滑缩放 |
| `F` / `L` / `M` | 居中全览 / 拓扑自动整理 / 开关小地图 |
| `F1–F7` / `1–9` | 展开建造分类 / 快捷选中设备 |
| `C` / `X` / `Del` | 吸管克隆 / 拆除模式 / 删除选中节点 |
| `Ctrl+C` / `Ctrl+V` | 复制 / 粘贴节点蓝图字符串 |
| `T` / `Q` / `I` / `J` / `P` | 科技树 / 任务书 / 中央仓库 / JEI 配方查询 / 产能统计 |
| `Tab` / `Space` / `Esc` | 折叠左侧追踪 / 暂停模拟 / 取消或返回主菜单 |

---

---

## 团队分工（5 人开发小组）

| 成员 | 岗位角色 | 核心职责与负责模块 |
|---|---|---|
| **郑信恩** | 项目负责人 / 主策划 | 立项统筹、核心玩法闭环设计、里程碑验收、版本发布与答辩统筹 |
| **付田** | 核心仿真程序 | `gt_sim.gd` 5 Hz 确定性仿真、64 位浮点能源网、3 槽离线存档、蓝图编解码、拓扑自动整理 |
| **张兴城** | 图形渲染与动效程序 | `node_canvas.gd` 物理四通道导管渲染、阻尼相机、60 FPS 进度插值、粒子特效、`gt_sfx.gd` 程序化音效 |
| **康靖骅** | 数据与数值策划 | 全 31 阶配方管线 (`scripts/gtl_*.py`)、23 档线圈、25 章 299 任务数值、Python 自动化 DAG 校验与回归测试 |
| **张浩然** | UI/UX 与技术美术 | `gt_theme.gd` 工业视觉主题、独立主界面 `main_menu.gd`、全分辨率零碰撞 `main_hud.gd` 重构、模板着色图标与演示视觉 |

---

## 项目文档索引

- [游戏策划企划书（含 5 人分工矩阵）](docs/proposal/GTL无限工业-游戏策划企划书.md)
- [版本更新日志 (CHANGELOG)](CHANGELOG.md) · [详细中文版更新日志](docs/changelog/版本更新日志.md)
- 团队周报：[第 01 周](docs/reports/weekly/第01周-团队周报.md) · [第 02 周](docs/reports/weekly/第02周-团队周报.md) · [第 03 周](docs/reports/weekly/第03周-团队周报.md)
- 个人日报（5 人独立归档）：
  - [01-项目负责与主策划（郑信恩）](docs/reports/daily/个人开发日报-01-项目负责与主策划.md)
  - [02-核心仿真程序（付田）](docs/reports/daily/个人开发日报-02-核心仿真程序.md)
  - [03-图形渲染与动效程序（张兴城）](docs/reports/daily/个人开发日报-03-图形渲染与动效程序.md)
  - [04-数据与数值策划（康靖骅）](docs/reports/daily/个人开发日报-04-数据与数值策划.md)
  - [05-UI与技术美术（张浩然）](docs/reports/daily/个人开发日报-05-UI与技术美术.md)
- 项目演讲：[答辩演讲 PPT（含内嵌备注演讲稿）](docs/presentation/GTL无限工业-项目答辩演讲PPT.pptx) · [演讲逐字稿与大纲](docs/presentation/演讲逐字稿与PPT大纲.md)
- 日语版本文档与答辩材料：[README_ja.md](README_ja.md) · [CHANGELOG_ja.md](CHANGELOG_ja.md) · [企画書 (JA)](docs_ja/proposal/GTL無限工業-ゲーム企画書.md) · [発表プレゼン PPTX (JA)](docs_ja/presentation/GTL無限工業-プロジェクト発表プレゼン.pptx)

---

## 开源协议

本项目源代码采用 [MIT License](LICENSE) 开源；游戏内贴图遵循对应开源素材许可协议（已严格剔除非许可素材包）。
