"""Extra Chapter 5 Authentic GTL10 Catalog: GTLAdditions 3.2c (SubSpace) & GTLsupb 3.1 Megastructures.

Covers iconic materials, fluids, wafers, and megastructures from:
- [gtladd3.2c亚空间版本]gtladditions-3.2.1Custom_SubSpace..jar (GTLAdditions 3.2c 亚空间版本)
- GTLsupb-3.1.beta.version.jar (GTLsupb 3.1 终极巨构扩展)

Highlights:
- Fluids & Alloys:
  * 饱和声子晶体溶液 / 无损声子传输介质 / 晶化原生质液 / 采掘精华液 / 宝藏精华液
  * 创律合金 (Creon) / 灿茶合金 (Mellion) / 原初恒坚钢 (Proto-Halkonite)
  * 声子晶体种晶 / 星辉掺杂单晶硅与晶圆 / 混沌·超凡·时空·原初 SoC 晶圆 / 超时空数据模块 / 灵珠 / 魔丸
- Legendary Megastructures (10):
  * 伏羲八卦锻天炉 (Fuxi Bagua Heaven Forging Furnace)
  * 太虚浊化阵 (Taixu Turbid Array)
  * 光之蚀梦者 (Lucid Etchdreamer)
  * 星云收割者 (Nebula Reaper)
  * 天基无尽集成矿石处理厂 (Space Infinity Integrated Ore Processor)
  * 亚空间航道枢纽工业集群 (Subspace Corridor Hub Industrial Array)
  * 枢纽卫星工厂 MK-4 (Nexus Satellite Factory MK-4)
  * 万界之瞳 (GTLsupb · Omniversal Eye)
  * 超恒星苍穹煅天舰 (GTLsupb · Forging Heaven Ship · 锻天八模组)
  * 超稳态环形奇迹空间站 (GTLsupb · Microcosm Foundry)

Icons:
- 100% LGPL-3.0 GTCEu 1.4.4 tinted pixel-art overlays (zero ARR binary assets copied).
"""

from typing import Any, Callable, Dict, List, Tuple


def _tva(t: int) -> float:
    return float(max(7, (8 * (4 ** t) * 15) // 16))


def get_extra5_add_supb_data(mcol: Callable[[str, str], str]) -> Dict[str, Any]:
    uv_c = "assets/gtceu/textures/block/casings/voltage/uv/side.png"
    uhv_c = "assets/gtceu/textures/block/casings/voltage/uhv/side.png"
    uev_c = "assets/gtceu/textures/block/casings/voltage/uev/side.png"
    uiv_c = "assets/gtceu/textures/block/casings/voltage/uiv/side.png"
    uxv_c = "assets/gtceu/textures/block/casings/voltage/uxv/side.png"
    opv_c = "assets/gtceu/textures/block/casings/voltage/opv/side.png"
    max_c = "assets/gtceu/textures/block/casings/voltage/max/side.png"
    ht_c = "assets/gtceu/textures/block/casings/gcym/high_temperature_smelting_casing.png"
    laser_c = "assets/gtceu/textures/block/casings/gcym/laser_safe_engraving_casing.png"
    asm_c = "assets/gtceu/textures/block/casings/gcym/large_scale_assembling_casing.png"
    atomic_c = "assets/gtceu/textures/block/casings/gcym/atomic_casing.png"
    fusion_c3 = "assets/gtceu/textures/block/casings/fusion/fusion_casing_mk3.png"

    # =========================================================================
    # 1. GTLADDITIONS 3.2c & GTLSUPB 3.1 FLUIDS, MATERIALS & WAFERS (16 items)
    # =========================================================================
    items: List[Tuple[str, str, str, bool, str, Tuple]] = [
        # Exotic Fluids (5)
        ("f_phonon_crystal_solution", "饱和声子晶体溶液 (mB)", "fluid", True, "f:gtladditions:phonon_crystal_solution",
         ("proc", "fluid", "#60f0d8")),
        ("f_phonon_medium", "无损声子传输介质 (mB)", "fluid", True, "f:gtladditions:phonon_medium",
         ("proc", "fluid", "#98ffff")),
        ("f_crystalline_protoplasm", "晶化原生质液 (mB)", "fluid", True, "f:gtladditions:crystalline_protoplasm",
         ("proc", "fluid", "#68ff8c")),
        ("f_mining_essence", "采掘精华液 (mB)", "fluid", True, "f:gtladditions:mining_essence",
         ("proc", "fluid", "#d89c48")),
        ("f_treasures_essence", "宝藏精华液 (mB)", "fluid", True, "f:gtladditions:treasures_essence",
         ("proc", "fluid", "#ffd848")),

        # Alloys & Crystals (5)
        ("phononic_seed_crystal", "声子晶体种晶 (GTLAdd)", "component", False, "gtladditions:phononic_seed_crystal",
         ("gt_tint", "assets/gtceu/textures/item/quantum_eye.png", "#68ffe0")),
        ("creon_ingot", "创律合金锭 (Creon · GTLAdd)", "ingot", False, "gtladditions:creon_ingot",
         ("mat", "ingot", "#6048d8")),
        ("mellion_ingot", "灿茶合金锭 (Mellion · GTLAdd)", "ingot", False, "gtladditions:mellion_ingot",
         ("mat", "ingot", "#e8a848")),
        ("proto_halkonite_ingot", "原初恒坚钢锭 (Proto-Halkonite)", "ingot", False, "gtladditions:proto_halkonite_ingot",
         ("mat", "ingot", "#ff7048")),
        ("suprachronal_data_module", "超时空数据模块 (GTLAdd)", "component", False, "gtladditions:suprachronal_data_module",
         ("gt_tint", "assets/gtceu/textures/item/data_orb.png", "#88f0ff")),

        # Advanced Wafers & GTLsupb Artifacts (6)
        ("starmetal_wafer_add", "星辉掺杂单晶硅晶圆 (GTLAdd)", "component", False, "gtladditions:starmetal_wafer",
         ("gt_tint", "assets/gtceu/textures/item/silicon_wafer.png", "#70c0ff")),
        ("chaos_soc_wafer", "混沌 SoC 晶圆 (GTLAdd)", "component", False, "gtladditions:chaos_soc_wafer",
         ("gt_tint", "assets/gtceu/textures/item/soc_wafer.png", "#c858ff")),
        ("extraordinary_soc_wafer", "超凡 SoC 晶圆 (GTLAdd)", "component", False, "gtladditions:extraordinary_soc_wafer",
         ("gt_tint", "assets/gtceu/textures/item/soc_wafer.png", "#ff9848")),
        ("primary_spacetime_soc_wafer", "时空原初 SoC 晶圆 (GTLAdd)", "component", False, "gtladditions:primary_soc_wafer",
         ("gt_tint", "assets/gtceu/textures/item/soc_wafer.png", "#ff58c8")),
        ("ling_zhu_core", "灵珠核心 (GTLsupb · 乾坤清气)", "component", False, "gtlsupb:ling_zhu",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#68e8ff")),
        ("mo_wan_core", "魔丸核心 (GTLsupb · 混元业火)", "component", False, "gtlsupb:mo_wan",
         ("gt_tint", "assets/gtceu/textures/item/quantum_star.png", "#ff4858")),
    ]

    # =========================================================================
    # 2. GTLADDITIONS 3.2c & GTLSUPB 3.1 MEGASTRUCTURES (10 buildings)
    # =========================================================================
    buildings: List[Tuple] = [
        ("inferno_cleft_smelting_vault", "炽隙裂炼穹 (GTLAdd · UV+ 裂炼巨构)", "endgame", "machine", "fuxi_bagua", 30, "fb_creon_mellion", "t_uv",
         {"uv_hull": 4, "tritanium_ingot": 16, "uv_circuit": 4},
         "GTLAdditions「炽隙裂炼穹」· 裂隙炉火冶铸创律合金(Creon)、灿茶合金(Mellion)与原初恒坚钢！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/gcym/mega_blast_furnace/overlay_front.png", (255, 195, 95), (255, 120, 45)), None),

        ("taixu_turbid_array", "太虚浊化阵 (GTLAdd · UHV+)", "endgame", "machine", "taixu_turbid", 30, "tx_phonon_protoplasm", "t_uhv",
         {"uhv_hull": 4, "creon_ingot": 8, "uhv_circuit": 4},
         "GTLAdditions「太虚浊化阵」· 声子晶格共振合成饱和声子晶体溶液、无损声子传输介质与晶化原生质液！",
         ("mach", atomic_c, "assets/gtceu/textures/block/multiblock/gcym/large_chemical_bath/overlay_front.png", (110, 245, 220), (80, 215, 255)), None),

        ("vientiane_transcription_node", "万象转录节点 (GTLAdd · UEV+ 声子光刻)", "endgame", "machine", "lucid_etch", 30, "le_soc_wafers", "t_uev",
         {"uev_hull": 4, "mellion_ingot": 8, "phononic_seed_crystal": 4, "uev_circuit": 4},
         "GTLAdditions「万象转录节点」· 声子激光光刻星辉晶圆、混沌/超凡/时空原初 SoC 晶圆与超时空数据模块！",
         ("mach", laser_c, "assets/gtceu/textures/block/multiblock/gcym/large_engraving_laser/overlay_front.png", (210, 140, 255), (255, 110, 220)), None),

        ("arcane_cache_vault", "密藏之匣 (GTLAdd · UIV+ 精华汲取)", "endgame", "machine", "nebula_reaper", 30, "nr_essence_harvest", "t_uiv",
         {"uiv_hull": 4, "proto_halkonite_ingot": 8, "uiv_circuit": 4},
         "GTLAdditions「密藏之匣」· 跨星系汲取采掘精华液、宝藏精华液、高能夸克胶子等离子体与星体原质！",
         ("mach", uiv_c, "assets/gtceu/textures/block/multiblock/large_miner/overlay_front.png", (255, 210, 105), (255, 155, 65)), None),

        ("space_infinity_ore_proc", "天基无尽集成矿石处理厂 (GTLAdd · UXV+)", "endgame", "machine", "space_inf_ore", 30, "siop_mega_refine", "t_uxv",
         {"uxv_hull": 4, "proto_halkonite_ingot": 12, "starmetal_wafer_add": 8, "uxv_circuit": 4},
         "GTLAdditions「天基无尽集成矿石处理厂」· 轨基一站式百倍矿处，以采掘/宝藏精华液直出高阶合金与硅岩！",
         ("mach", uxv_c, "assets/gtceu/textures/block/multiblock/gcym/large_maceration_tower/overlay_front.png", (165, 225, 255), (90, 185, 255)), None),

        ("subspace_corridor_hub", "亚空间航道枢纽工业集群 (GTLAdd 3.2c · OpV+)", "endgame", "machine", "subspace_hub", 30, "sch_subspace_core", "t_opv",
         {"opv_hull": 4, "suprachronal_data_module": 4, "primary_spacetime_soc_wafer": 4, "opv_circuit": 4},
         "GTLAdditions 3.2c「亚空间航道枢纽工业集群」· 贯通多维物流航道，并行调度枢纽卫星工厂与超时空合成！",
         ("mach", opv_c, "assets/gtceu/textures/block/multiblock/assembly_line/overlay_front.png", (120, 235, 255), (150, 120, 255)), None),

        ("nexus_satellite_mk4", "枢纽卫星工厂 MK-4 (GTLAdd 3.2c · MAX)", "endgame", "machine", "nexus_sat_mk4", 30, "ns4_satellite_burst", "t_max",
         {"max_hull": 4, "suprachronal_data_module": 8, "proto_halkonite_ingot": 16, "max_circuit": 4},
         "GTLAdditions 3.2c「枢纽卫星工厂 MK-4」· 亚空间航道终极轨道伴生工厂，成批量产创律/灿茶/原初恒坚与 SoC 晶圆！",
         ("mach", max_c, "assets/gtceu/textures/block/multiblock/gcym/large_assembler/overlay_front.png", (180, 245, 255), (255, 190, 120)), None),

        ("omniversal_eye_supb", "万界之瞳 (GTLsupb 3.1 · MAX+)", "endgame", "machine", "omniversal_eye", 30, "oe_lingzhu_mowan", "t_max",
         {"max_hull": 4, "infinity_ingot": 12, "spacetime_ingot": 12, "max_circuit": 4},
         "GTLsupb「万界之瞳」· 洞悉寰宇因果与乾坤两仪，凝练「灵珠」与「魔丸」并萃取万界奇迹之气！",
         ("mach", fusion_c3, "assets/gtceu/textures/block/machines/world_accelerator/overlay_front.png", (140, 230, 255), (255, 95, 140)), None),

        ("forging_heaven_ship", "超恒星苍穹煅天舰 (GTLsupb · 锻天八模组 · MAX+4)", "endgame", "machine", "forging_ship", 30, "fhs_eight_modules", "t_maxp4",
         {"max_hull": 8, "ling_zhu_core": 4, "mo_wan_core": 4, "shirabon_ingot": 8, "maxp4_circuit": 4},
         "GTLsupb「超恒星苍穹煅天舰」· 集成星煅/天工/寰世/奇点/造物/创生/虚无/永恒八大模组的超级星舰工厂！",
         ("mach", ht_c, "assets/gtceu/textures/block/multiblock/fusion_reactor/overlay_front.png", (255, 185, 110), (255, 90, 190)), None),

        ("microcosm_foundry_supb", "超稳态环形奇迹空间站 (GTLsupb · MAX+8)", "endgame", "machine", "microcosm_foundry", 30, "mf_miracle_ring", "t_maxp8",
         {"max_hull": 8, "ling_zhu_core": 8, "mo_wan_core": 8, "hqdm_ingot": 8, "maxp8_circuit": 4},
         "GTLsupb「超稳态环形奇迹空间站」· 环绕人造微宇宙的终极铸造环站，并行爆发重夸克简并、调律源金与永恒物质！",
         ("mach", asm_c, "assets/gtceu/textures/block/machines/world_accelerator_te/overlay_front.png", (255, 240, 165), (120, 255, 225)), None),
    ]

    # =========================================================================
    # 3. RECIPES (14 recipes across UV -> MAX+8, 100% reachable!)
    # =========================================================================
    recipes: List[Dict[str, Any]] = []

    def rec(rid, name, mtype, tier, inp, out, ticks=40, gate="t_max", src="GTLAdd/supb"):
        recipes.append({
            "id": rid, "name": name, "machineType": mtype, "tier": tier, "gate": gate,
            "input": inp, "output": out, "eut": _tva(tier), "steam": 0,
            "ticks": ticks, "seconds": max(0.6, round(ticks / 20.0, 2)),
            "circuit": None, "blastTemp": None, "chance": [], "source": src,
        })

    # UV -> UHV: Fuxi Bagua & Taixu Turbid
    rec("fb_creon_mellion", "伏羲八卦锻天炉 · 创律合金(Creon) + 灿茶合金(Mellion)", "fuxi_bagua", 8,
        {"tritanium_ingot": 4, "enriched_naquadria": 4, "f_helium_plasma": 1000},
        {"creon_ingot": 8, "mellion_ingot": 8}, ticks=40, gate="t_uv", src="GTLAdd 3.2c")
    rec("fb_proto_halkonite", "伏羲八卦锻天炉 · 原初恒坚钢 (Proto-Halkonite)", "fuxi_bagua", 10,
        {"creon_ingot": 4, "mellion_ingot": 4, "neutronium_ingot": 4, "f_phonon_medium": 1000},
        {"proto_halkonite_ingot": 12}, ticks=40, gate="t_uev", src="GTLAdd 3.2c")
    rec("tx_phonon_protoplasm", "太虚浊化阵 · 饱和声子晶体溶液 + 无损声子介质 + 晶化原生质液", "taixu_turbid", 9,
        {"creon_ingot": 2, "mellion_ingot": 2, "f_spatial_fluid": 1000, "f_neutron_plasma": 1000},
        {"f_phonon_crystal_solution": 4000, "f_phonon_medium": 4000, "f_crystalline_protoplasm": 4000, "phononic_seed_crystal": 8},
        ticks=40, gate="t_uhv", src="GTLAdd 3.2c")

    # UEV -> UIV -> UXV -> OpV: Lucid Etchdreamer, Nebula Reaper, Space Infinity Ore, Subspace Hub
    rec("le_soc_wafers", "光之蚀梦者 · 星辉晶圆 + 混沌/超凡 SoC 晶圆", "lucid_etch", 10,
        {"phononic_seed_crystal": 4, "silicon_ingot": 8, "f_phonon_medium": 2000},
        {"starmetal_wafer_add": 12, "chaos_soc_wafer": 8, "extraordinary_soc_wafer": 8},
        ticks=35, gate="t_uev", src="GTLAdd 3.2c")
    rec("le_primary_spacetime_soc", "光之蚀梦者 · 时空原初 SoC 晶圆 + 超时空数据模块", "lucid_etch", 12,
        {"chaos_soc_wafer": 4, "extraordinary_soc_wafer": 4, "proto_halkonite_ingot": 4, "f_crystalline_protoplasm": 2000},
        {"primary_spacetime_soc_wafer": 8, "suprachronal_data_module": 8},
        ticks=35, gate="t_uxv", src="GTLAdd 3.2c")
    rec("nr_essence_harvest", "星云收割者 · 采掘精华液 + 宝藏精华液 + 夸克胶子等离子体", "nebula_reaper", 11,
        {"f_spatial_fluid": 1000, "phononic_seed_crystal": 2},
        {"f_mining_essence": 6000, "f_treasures_essence": 6000, "f_quark_gluon": 4000},
        ticks=30, gate="t_uiv", src="GTLAdd 3.2c")
    rec("siop_mega_refine", "天基无尽集成矿石处理厂 · 精华液百倍提炼高阶合金", "space_inf_ore", 12,
        {"f_mining_essence": 2000, "f_treasures_essence": 2000, "naquadah_ore": 4},
        {"enriched_naquadria": 24, "neutronium_ingot": 16, "proto_halkonite_ingot": 16},
        ticks=30, gate="t_uxv", src="GTLAdd 3.2c")
    rec("sch_subspace_core", "亚空间航道枢纽工业集群 · 亚空间并行晶圆与数据流", "subspace_hub", 13,
        {"suprachronal_data_module": 2, "primary_spacetime_soc_wafer": 4, "f_phonon_medium": 2000},
        {"suprachronal_data_module": 6, "opv_circuit": 4, "f_miracle_gas": 4000},
        ticks=35, gate="t_opv", src="GTLAdd 3.2c")

    # MAX -> MAX+8: Nexus Satellite MK-4, Omniversal Eye, Forging Heaven Ship, Microcosm Foundry
    rec("ns4_satellite_burst", "枢纽卫星工厂 MK-4 · 轨道批量产线爆发", "nexus_sat_mk4", 14,
        {"f_mining_essence": 2000, "f_treasures_essence": 2000, "f_phonon_crystal_solution": 2000},
        {"creon_ingot": 32, "mellion_ingot": 32, "proto_halkonite_ingot": 32, "primary_spacetime_soc_wafer": 16},
        ticks=25, gate="t_max", src="GTLAdd 3.2c")
    rec("oe_lingzhu_mowan", "万界之瞳 (GTLsupb) · 乾坤两仪凝练灵珠 & 魔丸", "omniversal_eye", 14,
        {"infinity_ingot": 4, "spacetime_ingot": 4, "f_crystalline_protoplasm": 2000, "f_miracle_gas": 2000},
        {"ling_zhu_core": 8, "mo_wan_core": 8, "miracle_crystal": 8},
        ticks=40, gate="t_max", src="GTLsupb 3.1")
    rec("fhs_eight_modules", "超恒星苍穹煅天舰 · 锻天八模组 (磁物质+永恒+调律源金)", "forging_ship", 18,
        {"ling_zhu_core": 2, "mo_wan_core": 2, "proto_halkonite_ingot": 8, "f_miracle_gas": 4000},
        {"magmatter_ingot": 16, "eternity_ingot": 16, "shirabon_ingot": 16, "spacetime_singularity": 8},
        ticks=30, gate="t_maxp4", src="GTLsupb 3.1")
    rec("mf_miracle_ring", "超稳态环形奇迹空间站 · 环站高产重夸克简并 + 时空静滞", "microcosm_foundry", 22,
        {"ling_zhu_core": 4, "mo_wan_core": 4, "f_phonon_medium": 4000, "f_treasures_essence": 4000},
        {"hqdm_ingot": 24, "supratemporal_engine": 12, "astral_nexus_core": 12, "spacetime_stasis_core": 12},
        ticks=30, gate="t_maxp8", src="GTLsupb 3.1")

    # =========================================================================
    # 4. CHAPTER: GTLADDITIONS 3.2c & GTLSUPB 3.1 (10 quests)
    # =========================================================================
    chapter: Dict[str, Any] = {
        "id": "ch_extra5_add_supb",
        "index": 19,
        "tier": 22,
        "title": "外传 · GTLAdd 亚空间 & GTLsupb 巨构",
        "sourceFile": "gtladditions-3.2.1 + GTLsupb-3.1",
        "status": "complete",
        "desc": "完整收录十周目整合包中 GTLAdditions 3.2c（亚空间版本）与 GTLsupb 3.1 的核心流体、特种合金、声子/SoC 晶圆与十大终极巨构：伏羲八卦锻天炉 → 太虚浊化阵 → 光之蚀梦者 → 星云收割者 → 天基无尽矿处 → 亚空间航道枢纽集群 & 枢纽卫星工厂 MK-4 → 万界之瞳（灵珠/魔丸）→ 超恒星苍穹煅天舰 → 超稳态环形奇迹空间站！",
        "quests": [
            {"id": "qe5_fuxi_alloys", "title": "炽隙裂炼穹 · 创律与灿茶合金", "desc": "建造 GTLAdditions「炽隙裂炼穹」，炼出创律合金(Creon)与灿茶合金(Mellion)！",
             "targets": [{"kind": "building", "id": "inferno_cleft_smelting_vault", "count": 1}, {"kind": "item", "id": "creon_ingot", "count": 8}, {"kind": "item", "id": "mellion_ingot", "count": 8}],
             "reward": {"creon_ingot": 12, "mellion_ingot": 12}},
            {"id": "qe5_taixu_phonon", "title": "太虚浊化阵 · 声子传输介质与晶化原生质液", "desc": "建造「太虚浊化阵」，合成饱和声子晶体溶液、无损声子传输介质、晶化原生质液与声子晶体种晶！",
             "targets": [{"kind": "building", "id": "taixu_turbid_array", "count": 1}, {"kind": "item", "id": "phononic_seed_crystal", "count": 8}, {"kind": "item", "id": "f_phonon_medium", "count": 4000}],
             "reward": {"phononic_seed_crystal": 8}},
            {"id": "qe5_lucid_wafers", "title": "万象转录节点 & 原初恒坚钢", "desc": "锻造原初恒坚钢，建造「万象转录节点」刻蚀星辉晶圆、混沌与超凡 SoC 晶圆！",
             "targets": [{"kind": "building", "id": "vientiane_transcription_node", "count": 1}, {"kind": "item", "id": "proto_halkonite_ingot", "count": 12}, {"kind": "item", "id": "chaos_soc_wafer", "count": 8}],
             "reward": {"extraordinary_soc_wafer": 8}},
            {"id": "qe5_nebula_essence", "title": "密藏之匣 · 采掘与宝藏精华液", "desc": "建造「密藏之匣」，从深空星云汲取采掘精华液与宝藏精华液！",
             "targets": [{"kind": "building", "id": "arcane_cache_vault", "count": 1}, {"kind": "item", "id": "f_mining_essence", "count": 6000}, {"kind": "item", "id": "f_treasures_essence", "count": 6000}],
             "reward": {"f_treasures_essence": 6000}},
            {"id": "qe5_space_inf_ore", "title": "天基无尽集成矿石处理厂 & 时空原初 SoC", "desc": "建造天基无尽集成矿石处理厂，并用光之蚀梦者刻蚀时空原初 SoC 晶圆与超时空数据模块！",
             "targets": [{"kind": "building", "id": "space_infinity_ore_proc", "count": 1}, {"kind": "item", "id": "primary_spacetime_soc_wafer", "count": 8}, {"kind": "item", "id": "suprachronal_data_module", "count": 8}],
             "reward": {"suprachronal_data_module": 8}},
            {"id": "qe5_subspace_hub", "title": "亚空间航道枢纽工业集群 (GTLAdd 3.2c)", "desc": "建造 3.2c 亚空间版本核心奇观「亚空间航道枢纽工业集群」，贯通多维物流与算力！",
             "targets": [{"kind": "building", "id": "subspace_corridor_hub", "count": 1}],
             "reward": {"proto_halkonite_ingot": 16}},
            {"id": "qe5_nexus_mk4", "title": "枢纽卫星工厂 MK-4", "desc": "部署「枢纽卫星工厂 MK-4」，在轨道上成批量产 GTLAdd 全部高级合金与晶圆！",
             "targets": [{"kind": "building", "id": "nexus_satellite_mk4", "count": 1}],
             "reward": {"primary_spacetime_soc_wafer": 12}},
            {"id": "qe5_omniversal_eye", "title": "万界之瞳 (GTLsupb) · 灵珠与魔丸", "desc": "建造 GTLsupb 标志性巨构「万界之瞳」，炼出乾坤双核——灵珠与魔丸！",
             "targets": [{"kind": "building", "id": "omniversal_eye_supb", "count": 1}, {"kind": "item", "id": "ling_zhu_core", "count": 8}, {"kind": "item", "id": "mo_wan_core", "count": 8}],
             "reward": {"ling_zhu_core": 8, "mo_wan_core": 8}},
            {"id": "qe5_forging_ship", "title": "超恒星苍穹煅天舰 (锻天八模组 · MAX+4)", "desc": "建造 GTLsupb「超恒星苍穹煅天舰」，启动星煅/天工/寰世/奇点/造物/创生/虚无/永恒八模组！",
             "targets": [{"kind": "building", "id": "forging_heaven_ship", "count": 1}],
             "reward": {"shirabon_ingot": 16, "eternity_ingot": 16}},
            {"id": "qe5_microcosm_ring", "title": "超稳态环形奇迹空间站 (GTLsupb · MAX+8)", "desc": "建造「超稳态环形奇迹空间站」，环绕微宇宙量产重夸克简并物质与时空静滞核心！",
             "targets": [{"kind": "building", "id": "microcosm_foundry_supb", "count": 1}],
             "reward": {"hqdm_ingot": 24}},
        ],
    }

    return {
        "items": items,
        "buildings": buildings,
        "recipes": recipes,
        "chapter": chapter,
    }
