# GTL 無限工業 (GTL Infinity Industry)

> 言語 / Language：[简体中文 (README.md)](README.md) | **日本語**

**Godot 4.8** で開発された、GregTech 系ノード配線型工場建設シミュレーションゲームです。**ULV → MAX（メイン 15 段階）** および任意の **MAX+1 → MAX+16 超限拡張** の全 31 電圧ティアを網羅し、ノード設計図配線、マルチブロック構造組立、全レシピ対応 JEI/EMI 逆引き計算、**中国語／日本語リアルタイム言語切替**、そして決定的 5 Hz 工場シミュレーションエンジンを統合しています。

---

## 主な特徴

- **全 31 電圧ティアの圧倒的工業ボリューム**
  - **7,969** 種のアイテム・流体（Minecraft 1.20.1 バニラ＋12 惑星鉱石＆32 種希ガス＋AE2/ExtendedAE＋Re-Avaritia＋GTCEu 655/655 全素材＋HK3GTL-1.3.24 全量収録）
  - **1,077** 種の建設可能設備（GTLCore 人工恒星/圧縮核融合＋GTLAdditions 18 種終盤巨構＋AE2 組立マトリクス＋Re-Avaritia＋12 惑星基地＋Minecraft 16 種設備＋GTCEu ULV→OpV＋GTNH スターゲート＋HK3GTL 全 83 種律者奇観）
  - **15,427** 件の機械レシピ（Minecraft バニラ＋12 惑星採掘・大気希ガス精留＋AE2/Avaritia＋HK3GTL 全 2,392 公式レシピ＋GTCEu 全レシピ網羅）
  - **23** 段階の電気高炉（EBF）加熱コイル（1,800K 白銅 → 360,000K 終焉大統一）
  - **166** ノードの分散型分岐技術ツリー（HK3GTL 公式 101 研究課題＋MV 以降 CWU 演算力リアルタイム研究）、**35** 章 **426** 件の報酬付きクエスト帳、**26** 項目のメインマイルストーン
- **決定的 5 Hz ノード配線シミュレーションエンジン (`GTSim`)**
  - 5 チャネル物理分離配管網：`item`（アイテム）、`fluid`（流体）、`steam`（蒸気）、`eu`（電力）、`circuit`（1–32 番プログラム回路信号）
  - IEEE 754 倍精度 64bit 浮動小数点エネルギー網により、`8 EU/t` から `36.89 EEU/t` までオーバーフロー無しで安定計算
  - マルチ配線均等分配＋専用 1→3 分配器＆3→1 合流器、並列制御ハッチ（1×–1024×）、グローバル無線電力網、CWU/s 演算研究、クリーンルーム／無菌クリーンルーム系統
  - 3 スロットローカル永続セーブ ＋ オフライン放置生産精算 ＋ カスタム設計図ライブラリ（追加/削除）＆クリップボード文字列 (`GTLBP1:`)
- **インダストリアル UI・物理導管描画・中日バイリンガル対応**
  - 製図台スタイルの独立タイトル画面（再開 / 空白新規工場 / 3 スロット管理 / 設計図ライブラリ / 設定・カスタム背景テーマ色 / 日本語切替）
  - 技術ツリー (`T`)・クエスト帳 (`Q`)・マイルストーン (`K`) の独立パネル、下部建設バーの解放済フィルタ＆電圧ティア絞り込み対応
  - 60 FPS 補間プログレスバー、導管上を流れる実アイコン、流体スラグ・蒸気カプセル・高圧放電演出、稼働ギア回転とパーティクルフィードバック
  - ゲーム内リアルタイム **简体中文 ⇄ 日本語** 切替（`gt_i18n.gd` により全画面および 5,407 アイテム名を即時翻訳・設定保存）

---

## リポジトリ構成

```text
GTL-Infinity-Industry-GitHub/
├── .github/                      # GitHub Issue / PR テンプレート
├── docs/                         # 中国語版ドキュメント・発表資料
├── docs_ja/                      # 日本語版プロジェクトドキュメント一式
│   ├── proposal/                 # ゲーム企画書（5名体制分工マトリクス付）
│   ├── changelog/                # 詳細バージョン更新履歴
│   ├── reports/
│   │   ├── weekly/               # チーム週報（第 01–10 週・全 10 週分）
│   │   └── daily/                # 個人開発日報（全 5 名分）
│   └── presentation/             # 日本語プロジェクト発表 PPTX（発表ノート内蔵）＆原稿
├── godot_gtl/                    # Godot 4.8 完全ソースコード＆アセット
│   ├── assets/                   # UI・アイテム・設備 64×64 PNG テクスチャ
│   ├── data/                     # gtl_max16.json 等のデータカタログ
│   ├── scenes/                   # メインシーン main.tscn
│   ├── scripts/
│   │   ├── autoload/             # GTData / GTSfx / GTSim シングルトン
│   │   ├── ui/                   # GTTheme / GTI18n / MainMenu / MainHUD / MachineGUI / JEI / TechTree / Stats / Minimap
│   │   └── world/                # NodeCanvas ノードキャンバス・描画エンジン
│   ├── export_presets.cfg        # Windows デスクトップ書き出し設定
│   └── project.godot             # Godot 4.8 プロジェクト設定
├── scripts/                      # Python データ生成・DAG到達性検証・物理安全テスト
├── README.md / README_ja.md      # 中・日バイリンガル README
├── CHANGELOG.md / CHANGELOG_ja.md# Keep-a-Changelog 形式更新履歴
├── CONTRIBUTING.md               # コントリビューションガイド
└── LICENSE                       # MIT License
```

---

## クイックスタート



## ショートカットキー一覧

| キー | 機能 |
|---|---|
| `WASD` / 右ドラッグ / ホイール | キャンバス移動 / カーソル位置中心のスムーズズーム |
| `F` / `L` / `M` | 全体フィット表示 / トポロジー自動整列 / ミニマップ切替 |
| `F1–F7` / `1–9` | 建設カテゴリ展開 / スロット設備のクイック選択 |
| `C` / `X` / `Del` | スポイト複製 / 撤去モード / 選択ノード削除 |
| `Ctrl+C` / `Ctrl+V` | ノード設計図文字列のコピー / 貼り付け |
| `T` / `Q` / `K` / `I` / `J` / `P` | 技術ツリー / クエスト帳 / マイルストーン / 中央倉庫 / JEI 検索 / 生産統計 |
| `Tab` / `Space` / `Esc` | 左パネル折畳 / シミュレーション一時停止 / キャンセル・メニュー |

---

## 開発チーム体制（5 名分業）

| メンバー | 担当役割 | 主な責務・担当モジュール |
|---|---|---|
| **鄭 信恩（R2E1・代表）** | PM / リードプランナー | 企画統括、コアサイクル設計、マイルストーン検収、リリース管理、発表統括 |
| **付 田（R2E1）** | コアシミュレーション | `gt_sim.gd` 5 Hz 決定的物理、64bit 浮動小数点電力網、3 スロットオフラインセーブ、設計図符号化、トポロジー整列 |
| **張 興城（R2E1）** | 描画・アニメーション | `node_canvas.gd` 4 チャネル物理導管描画、減衰カメラ、60 FPS 補間、パーティクル演出、`gt_sfx.gd` 手続き音源 |
| **康 靖驊（R2E1）** | データ・バランス企画 | 全 31 段階レシピ生成パイプライン (`scripts/gtl_*.py`)、23 種コイル、25 章 299 クエスト数値設計、DAG 自動検証 |
| **張 浩然（R2E1）** | UI/UX・テクニカルアート | `gt_theme.gd` 工業テーマ、`gt_i18n.gd` 中日多言語基盤、`main_menu.gd` / `main_hud.gd` ゼロ干渉レイアウト、アイコン着色・発表資料ビジュアル |

---

## 日本語ドキュメント一覧

- [ゲーム企画書（5 名体制分工マトリクス収録）](docs_ja/proposal/GTL無限工業-ゲーム企画書.md)
- [バージョン更新履歴 (CHANGELOG_ja.md)](CHANGELOG_ja.md) · [詳細リリースノート](docs_ja/changelog/バージョン更新履歴.md)
- チーム週報（全 10 週）：[第 01 週](docs_ja/reports/weekly/第01週-チーム週報.md) · [第 02 週](docs_ja/reports/weekly/第02週-チーム週報.md) · [第 03 週](docs_ja/reports/weekly/第03週-チーム週報.md) · [第 04 週](docs_ja/reports/weekly/第04週-チーム週報.md) · [第 05 週](docs_ja/reports/weekly/第05週-チーム週報.md) · [第 06 週](docs_ja/reports/weekly/第06週-チーム週報.md) · [第 07 週](docs_ja/reports/weekly/第07週-チーム週報.md) · [第 08 週](docs_ja/reports/weekly/第08週-チーム週報.md) · [第 09 週](docs_ja/reports/weekly/第09週-チーム週報.md) · [第 10 週](docs_ja/reports/weekly/第10週-チーム週報.md)
- 個人開発日報（全 5 名分）：
  - [01-PM・リードプランナー（鄭 信恩）](docs_ja/reports/daily/個人開発日報-01-PM・リードプランナー.md)
  - [02-コアシミュレーション（付 田）](docs_ja/reports/daily/個人開発日報-02-コアシミュレーション.md)
  - [03-描画・アニメーション（張 興城）](docs_ja/reports/daily/個人開発日報-03-描画・アニメーション.md)
  - [04-データ・バランス企画（康 靖驊）](docs_ja/reports/daily/個人開発日報-04-データ・バランス企画.md)
  - [05-UI・テクニカルアート（張 浩然）](docs_ja/reports/daily/個人開発日報-05-UI・テクニカルアート.md)
- プロジェクト発表資料：[日本語発表プレゼン PPTX（スライドノートに発表原稿内蔵）](docs_ja/presentation/GTL無限工業-プロジェクト発表プレゼン.pptx) · [発表原稿・スライド構成案](docs_ja/presentation/発表原稿・スライド構成案.md)
- プロジェクト演習発表会 出展用紙（京都コンピュータ学院・R2E1）：[出展用紙 Word (.docx)](docs_ja/submission/プロジェクト演習発表会-出展用紙-GTL無限工業.docx) · [出展用紙 PDF (.pdf)](docs_ja/submission/プロジェクト演習発表会-出展用紙-GTL無限工業.pdf)

---


オープンソースライセンスおよび素材・著作権表示 (ASSETS NOTICE)

言語 / Language：简体中文 (ASSETS_NOTICE.md) | 日本語

本プロジェクト（GTL 無限工業 / GTL Infinity Industry）は、非商用の学習・教育およびプロジェクト演習発表会向けに制作された工場建設シミュレーションゲームです。当チームによるオリジナルコードとサードパーティ由来の素材・データの権利関係を明確にするため、以下にすべてのライセンスと出典を記載します。

1. オリジナルコンテンツ（MIT License）

以下の当チーム独自開発コンテンツには、リポジトリ直下の LICENSE（MIT License）が適用されます：

Godot 4.8 GDScript ソースコード一式（godot_gtl/scripts/：GTSim 5 Hz シミュレーションエンジン、GTData、GTSfx、NodeCanvas、GTTheme、GTI18n、MainMenu、MainHUD、MachineGUI、JEIPanel、TechTreePanel、StatsPanel、MinimapPanel、OnboardingGuide 等）
シーン・プロジェクト設定（godot_gtl/scenes/、project.godot、export_presets.cfg）
Python ビルド・検証・書き出しスクリプト（scripts/*.py）
オリジナルアイコンおよび UI 素材（godot_gtl/icon.png、godot_gtl/icon.ico、godot_gtl/assets/icons/ui/*.png、手続き生成バッジアイコン）
企画書・週報・日報・発表スライド・原稿一式（docs/、docs_ja/）
使用ゲームエンジン
Godot Engine 4.8 — MIT License（Copyright © 2014-present Godot Engine contributors, Copyright © 2007-2014 Juan Linietsky, Ariel Manzur）
2. オープンソースコミュニティ MOD 由来の素材・データ

以下のテクスチャ・名称・レシピ体系は各オープンソース MOD に由来します。これらは本リポジトリの MIT License の対象外であり、それぞれのオリジナルライセンスに従います：

プロジェクト名	バージョン	著作者 / チーム	元ライセンス	本作での利用範囲
GregTechCEu Modern (GTCEu)	1.20.1-1.4.4	KilaBash, screret, serenibyss, Tech22, YoungOnion, Mikerooni, Ghostipedia 他	LGPL-3.0	電圧筐体・単機/マルチブロック前面オーバーレイ、GCYM テクスチャ、655 素材と基本レシピ体系
GTLCore	1.2.3.0-fix9	POWSDSSAG, EasterFG, Maple	LGPL-3.0	12 惑星ワールドフラグメント画像、人工恒星・圧縮核融合・ナノ鍛造炉等の設備設定
GTL Additions	3.2.1	アドニス、疏影	LGPL-3.0	終盤マルチブロック巨構（惑星電離収束塔、恒星鍛造炉、衛星工場等）設定
GTMThings	1.3.5	liansishen	LGPL-3.0	LV/MV/HV デジタル採掘機設定
Applied Energistics 2 (AE2)	15.4.10	TeamAppliedEnergistics	LGPL-3.0（コード）/ CC BY-NC-SA 3.0（アセット）	ME コントローラ・刻印機・充電器・物質凝縮器・分子組立機およびストレージ部品テクスチャ
ExtendedAE	1.4.12	GlodBlock	LGPL-3.0	拡張刻印機・拡張分子組立機・組立マトリクス等のテクスチャおよび設定
Re-Avaritia-forged	1.3.8.3	cnlimiter, Asek3, MikhailTapio	MIT	中性子収集機・中性子圧縮機・9×9 究極作業台およびアイテムテクスチャ
GT: New Horizons (GTNH)	Community Pack	GTNH Team	LGPL-3.0 / コミュニティ	時代進行構成、コークス炉・クリーンルーム・UU マター・スターゲート等のゲームデザイン参考
3. 著作権保護対象・非オープンソース素材に関する重要なお知らせ

以下のサードパーティ素材は All Rights Reserved または独自ライセンス であり、オープンソース（MIT）ではありません。すべての権利は各権利者に帰属します：

出典	権利者 / 著作者	ライセンス状態	該当素材	利用・公開時の注意事項
Minecraft 1.20.1 バニラ資産	Mojang Studios / Microsoft	All Rights Reserved（Minecraft EULA 準拠）	mc_* バニラドット絵テクスチャ、バニラ作業台・製錬・ディメンションレシピ	Minecraft 公式製品ではなく、Mojang または Microsoft の承認・提携を受けたものではありません。非商用の個人学習・学内発表用途に限定してください
Ad Astra	Alex Nijjar	Terrarium License	惑星環境テクスチャ、デッシュ/オストラム/カロライト鉱石・ロケット関連テクスチャ	Terrarium License に従い、商用利用や無断再配布を行わないでください
HK3GTL (1.3.24)	空之律者-西琳大人（派生世界観の原著作権は miHoYo / HoYoverse に帰属）	All Rights Reserved（全権利留保）	hk3_* アイテム/流体/16 段階電圧筐体/律者奇観オーバーレイ、公式プロセスレシピ、101 研究課題テキスト	全権利留保のため、個人学習・学内非商用展示に限定してください。GitHub 等で一般公開・配布する場合は、必ず著作者の書面許諾を得るか、オリジナル素材へ差し替えてください
4. 公開・配布に関する運用方針
学内発表・個人学習（非商用クローズド環境）：本 ASSETS_NOTICE_ja.md を添付した上で、教育目的のデモンストレーションとして運用します。
GitHub 等での一般公開時：MIT ライセンス対象となる当チームのオリジナルコード・スクリプト・ドキュメントのみを公開し、サードパーティ非自由素材（Minecraft バニラ / Ad Astra / HK3GTL 等）はユーザーがローカル環境で正当に所持するファイルから scripts/expand-*.py で生成する運用を推奨します。
権利者様からのご連絡：万一、権利上の問題がございましたら Issue またはメンテナまでご連絡ください。確認次第、速やかに該当ファイルを削除いたします