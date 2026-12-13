# GTL 无限工业 (GTL Infinity Industry)（仅限学习与校内非商演示）

> 语言 / Language：**简体中文** | [日本語 (README_ja.md)](README_ja.md)

基于 **Godot 4.8** 开发的格雷科技节点连线建厂模拟游戏。完整涵盖 **ULV → MAX（15 阶主线）** 及可选 **MAX+1 → MAX+16 超限扩展** 共 31 档电压体系，结合节点蓝图连线、多方块结构配置、全量 JEI/EMI 配方查询、**中/日双语实时切换** 与确定性 5 Hz 工厂仿真引擎。

---

## 核心特性（仅限学习与校内非商演示）

- **全 31 阶工业内容体系**
  - **7,969** 种可玩物品与流体（我的世界 1.20.1 全原版 + 12 颗星球矿产与 32 种星球气体 + AE2/ExtendedAE + 无尽贪婪 + GTCEu 655/655 全材料 + HK3GTL-1.3.24 全量贴图）
  - **1,077** 台可建造机器与巨构（GTLCore 人造恒星/压缩聚变/纳米锻炉 + GTLAdditions 18 座超限巨构 + AE2/ExtendedAE 装配矩阵 + 无尽贪婪 + 12 星球基地 + 我的世界 16 座工作台/维度站 + GTCEu ULV→OpV + GTNH 星门 + HK3GTL 83 座律者奇观）
  - **15,427** 条机器配方（完整覆盖 Minecraft 原版 + 12 星球采掘/大气精馏 + AE2/无尽贪婪 + GTCEu + HK3GTL 全 2,392 官方配方）
  - **23** 档电力高炉加热线圈（1,800K 白铜 → 360,000K 终焉大统一）
  - **166** 节点分散式分支科技树（含 HK3GTL 官方 101 项科研课题 + MV+ 实时 CWU 算力科研）、**35** 章 **426** 项可领奖任务书、**26** 项主线里程碑
- **确定性 5 Hz 节点连线仿真引擎 (`GTSim`)**
  - 五通道物理隔离管网：`item`（物品）、`fluid`（流体）、`steam`（蒸汽）、`eu`（电力）、`circuit`（1–32 号编程电路信号）
  - IEEE 754 64 位浮点能源管网，原生支撑 `8 EU/t` 至 `36.89 EEU/t` 无溢出
  - 多线均分轮询 + 专用 1→3 分流器与 3→1 合并器、并行控制仓（1×–1024×）、无线电网、CWU/s 算力科研与超净室/无菌超净室系统
  - 3 槽位本地持久化存档 + 离线挂机产能结算 + 可自定义增删蓝图库 & 剪贴板蓝图字符串导入导出 (`GTLBP1:`)
- **工业风无遮挡 UI 与物理导管渲染**
  - 独立工程制图主界面（继续工厂 / 空白新建 / 存档管理 / 蓝图库 / 设置与键位 / 自定义背景主题色）
  - 科技树 (`T`)、任务书 (`Q`)、里程碑 (`K`) 独立面板，底部建造栏支持仅显示已解锁与电压阶段筛选
  - 60 FPS 平滑进度插值、物品导管真实图标运送、流体/蒸汽/高压电弧可视化、运行齿轮与粒子反馈

---

## 仓库目录结构（仅限学习与校内非商演示）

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


## 快捷键一览（仅限学习与校内非商演示）

| 快捷键 | 功能 |
|---|---|
| `WASD` / 右键拖拽 / 滚轮 | 平移画布 / 光标定点平滑缩放 |
| `F` / `L` / `M` | 居中全览 / 拓扑自动整理 / 开关小地图 |
| `F1–F7` / `1–9` | 展开建造分类 / 快捷选中设备 |
| `C` / `X` / `Del` | 吸管克隆 / 拆除模式 / 删除选中节点 |
| `Ctrl+C` / `Ctrl+V` | 复制 / 粘贴节点蓝图字符串 |
| `T` / `Q` / `K` / `I` / `J` / `P` | 科技树 / 任务书 / 里程碑 / 中央仓库 / JEI 配方查询 / 产能统计 |
| `Tab` / `Space` / `Esc` | 折叠左侧追踪 / 暂停模拟 / 取消或返回主菜单 |

---

---

## 团队分工（5 人开发小组）（仅限学习与校内非商演示）

| 成员 | 岗位角色 | 核心职责与负责模块 |
|---|---|---|
| **郑信恩** | 项目负责人 / 主策划 | 立项统筹、核心玩法闭环设计、里程碑验收、版本发布与答辩统筹 |
| **付田** | 核心仿真程序 | `gt_sim.gd` 5 Hz 确定性仿真、64 位浮点能源网、3 槽离线存档、蓝图编解码、拓扑自动整理 |
| **张兴城** | 图形渲染与动效程序 | `node_canvas.gd` 物理四通道导管渲染、阻尼相机、60 FPS 进度插值、粒子特效、`gt_sfx.gd` 程序化音效 |
| **康靖骅** | 数据与数值策划 | 全 31 阶配方管线 (`scripts/gtl_*.py`)、23 档线圈、25 章 299 任务数值、Python 自动化 DAG 校验与回归测试 |
| **张浩然** | UI/UX 与技术美术 | `gt_theme.gd` 工业视觉主题、独立主界面 `main_menu.gd`、全分辨率零碰撞 `main_hud.gd` 重构、模板着色图标与演示视觉 |

---

## 项目文档索引（仅限学习与校内非商演示）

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


# 开源协议与第三方素材版权说明 (ASSETS NOTICE)

> 语言 / Language：**简体中文** | [日本語 (ASSETS_NOTICE_ja.md)](ASSETS_NOTICE_ja.md)

本项目（**GTL 无限工业 / GTL Infinity Industry**）为非商业学习与课程展示用独立工业仿真作品。为清晰区分**原创代码**与**第三方引用素材/配方数据**的权利归属，现将全部许可协议与素材来源逐项列明如下。

---

## 一、本项目原创部分（MIT License）

以下由本团队完全独立编写或制作的原创内容，适用仓库根目录 [LICENSE](LICENSE) 中的 **MIT License**：

- **全部 Godot 4.8 GDScript 源代码**（`godot_gtl/scripts/`：`GTSim` 5 Hz 节点仿真引擎、`GTData`、`GTSfx` 程序化音频、`NodeCanvas` 物理导管渲染器、`GTTheme`、`GTI18n` 双语系统、`MainMenu`、`MainHUD`、`MachineGUI`、`JEIPanel`、`TechTreePanel`、`StatsPanel`、`MinimapPanel`、`OnboardingGuide` 等）
- **场景与工程配置文件**（`godot_gtl/scenes/`、`project.godot`、`export_presets.cfg`）
- **自动化构建、校验与打包脚本**（`scripts/*.py`）
- **本项目原创图标与 UI 资产**（`godot_gtl/icon.png`、`godot_gtl/icon.ico`、`godot_gtl/assets/icons/ui/*.png` 及程序化生成的背景/徽章图标）
- **全部企划书、周报、日报、演讲稿与 PPT 文档**（`docs/`、`docs_ja/`）

### 游戏引擎许可
- **Godot Engine 4.8** — **MIT License**（Copyright © 2014-present Godot Engine contributors, Copyright © 2007-2014 Juan Linietsky, Ariel Manzur）

---

## 二、开源社区模组素材与配方参考（遵循各自原开源协议）

下列游戏内物品/设备贴图、名称及配方体系参考或提取自社区开源 Minecraft 模组；**这些资产不适用本项目的 MIT License，而是继续受其各自原始开源协议约束**：

| 项目名称 | 版本 | 原作者 / 团队 | 原始许可协议 | 本项目使用范围 |
|---|---|---|---|---|
| **GregTechCEu Modern (GTCEu)** | `1.20.1-1.4.4` | KilaBash, screret, serenibyss, Tech22, YoungOnion, Mikerooni, Ghostipedia 等 | **LGPL-3.0** | 电压外壳、单机与多方块前置贴图、GCYM 贴图、655 阶材料与基础配方体系 |
| **GTLCore** | `1.2.3.0-fix9` | POWSDSSAG, EasterFG, Maple | **LGPL-3.0** | GTL 多方块设定、12 颗星球世界碎片贴图、人造恒星/压缩聚变/纳米锻炉等扩展设备 |
| **GTL Additions** | `3.2.1` | アドニス、疏影 | **LGPL-3.0** | 终局多方块巨构（行星电离汇流塔、奥术星图、恒星锻炉、枢纽卫星工厂等）设定 |
| **GTMThings** | `1.3.5` | liansishen | **LGPL-3.0** | LV/MV/HV 数字型采矿机设定 |
| **Applied Energistics 2 (AE2)** | `15.4.10` | TeamAppliedEnergistics | **LGPL-3.0**（代码）/ **CC BY-NC-SA 3.0**（美术资源） | ME 控制器、压印器、充能器、物质聚合器、分子装配室及处理器/存储组件贴图 |
| **ExtendedAE** | `1.4.12` | GlodBlock | **LGPL-3.0** | 扩展压印器、扩展分子装配室、装配矩阵、水晶装配器、回路切片机贴图与设定 |
| **Re-Avaritia-forged** | `1.3.8.3` | cnlimiter, Asek3, MikhailTapio | **MIT** | 中子态素收集器、中子压缩机、9×9 终极工作台及无尽贪婪物品贴图 |
| **GT: New Horizons (GTNH)** | Community Pack | GTNH Team | **LGPL-3.0** / 社区开源 | 经典工业阶段节奏、焦炉/超净室/UU 物质/星门等玩法设计参考 |

> **说明**：遵循 LGPL-3.0 与 CC BY-NC-SA 3.0 协议要求，本项目仅作**非商业学习、交流与教育展示**，并完整保留上述原作者署名与协议说明。

---

## 三、受版权保护 / 非开源第三方素材特别声明（重要）

以下第三方素材**不属于开源协议（Non-OSS / All Rights Reserved / 专有许可）**，其版权完全归属于各自权利人。**本项目不对其主张任何权利，亦不通过 MIT License 对其再授权**：

| 来源项目 | 权利人 / 作者 | 原始许可状态 | 涉及内容 | 合规使用提醒 |
|---|---|---|---|---|
| **Minecraft 1.20.1 原版资产** | Mojang Studios / Microsoft | **All Rights Reserved**（受 [Minecraft EULA](https://www.minecraft.net/en-us/eula) 与 Usage Guidelines 约束） | `mc_*` 原版像素贴图（16×16 放大至 64×64）、原版工作台/熔炉/维度配方 | **非官方 Minecraft 产品；未经 Mojang 或 Microsoft 批准或关联**。仅限个人学习与本地演示，请勿用于商业分发或将原版资产单独打包出售 |
| **Ad Astra** | Alex Nijjar | **Terrarium License** | 太阳系行星贴图、戴斯/紫金/耐热金属/寒冰碎片、燃油精炼机/凛冰冻结装置等贴图 | 遵循 Terrarium License 约束，不得用于商业用途或冒用原作者名义分发 |
| **HK3GTL (`1.3.24`)** | 空之律者-西琳大人（及相关崩坏世界观衍生设定版权归 miHoYo / HoYoverse） | **All Rights Reserved（保留所有权利）** | `hk3_*` 物品/流体/16 阶电压机壳/律者奇观前置贴图、官方工业与奇观配方、101 项科研课题文本 | **保留所有权利**，仅限本地学习研究与校内非商业展示；**如需公开发布至 GitHub 或对外分发包含该素材的可执行包，务必提前取得原作者书面授权，或替换为自绘/开源替代贴图与文本** |

---

## 四、公开发布前的合规建议（致团队与二次开发者）

1. **个人学习 / 校内课程答辩（非商业闭环演示）**：可保留当前完整资产，并在演示文稿与文档中保留本 `ASSETS_NOTICE.md` 致谢与版权声明。
2. **公开发布至 GitHub 公共仓库或开源社区分发**：
   - 推荐只公开上传本项目 **MIT 原创代码与脚本**（`godot_gtl/scripts/`、`godot_gtl/scenes/`、`scripts/`、原创 UI/程序图标与文档）；
   - 对于 **Minecraft 原版**、**Ad Astra** 与 **HK3GTL (All Rights Reserved)** 的贴图与数据，建议改为**由用户在本地自行提供正版客户端/模组包后运行 `scripts/expand-*.py` 本地提取生成**，或在获得相应权利人授权后再随仓库分发。
3. **侵权下架响应**：如任何原作者或版权方认为本项目中存在未经许可的内容，请通过 Issue 或联系仓库维护者，我们将在核实后第一时间移除相关文件。
