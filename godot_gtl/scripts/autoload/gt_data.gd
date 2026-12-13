extends Node
## GTData: Data-driven GTL10 catalog, i18n (zh / ja) & texture cache loaded from res://data/*.json.

signal language_changed(new_lang: String)
signal blueprints_changed
signal theme_changed

const GTI18n = preload("res://scripts/ui/gt_i18n.gd")
const SETTINGS_PATH := "user://gtl_settings.json"
const BLUEPRINTS_PATH := "user://gtl_blueprints.json"

var lang: String = "zh" # "zh" | "ja"
var ui_scale: float = 0.0 # 0.0 = auto-match OS DPI, else 1.0 / 1.25 / 1.5
var theme_bg_hex: String = "#F3F5FA"
var custom_blueprints: Array = []

var items: Array = []
var items_by_id: Dictionary = {}

var buildings: Array = []
var buildings_by_id: Dictionary = {}

var recipes: Array = []
var recipes_by_id: Dictionary = {}
var recipes_by_type: Dictionary = {}

var techs: Array = []
var techs_by_id: Dictionary = {}

var milestones: Array = []
var deposits: Array = []
var deposits_by_id: Dictionary = {}
var coils: Array = []
var coils_by_id: Dictionary = {}
var chapters: Array = []
var quests_by_id: Dictionary = {}

# JEI reverse indexes
var producers_by_item: Dictionary = {}
var usages_by_item: Dictionary = {}

# Reference indexes from full GTL10 database (1446 materials, 1104 fluids, 31 tiers)
var materials_index: Array = []
var fluids_index: Array = []
var tiers_index: Array = []

var _tex_cache: Dictionary = {}
var _tint_cache: Dictionary = {}


func _ready() -> void:
	_load_settings()
	_load_custom_blueprints()
	_load_all()


func _load_settings() -> void:
	if not FileAccess.file_exists(SETTINGS_PATH):
		return
	var f := FileAccess.open(SETTINGS_PATH, FileAccess.READ)
	if f == null:
		return
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	if typeof(parsed) == TYPE_DICTIONARY:
		var saved_lang: String = str(parsed.get("lang", "zh"))
		if saved_lang == "zh" or saved_lang == "ja":
			lang = saved_lang
		var saved_scale: float = float(parsed.get("ui_scale", 0.0))
		if saved_scale == 0.0 or (saved_scale >= 0.95 and saved_scale <= 1.75):
			ui_scale = saved_scale
		var saved_bg: String = str(parsed.get("theme_bg_hex", "#F3F5FA"))
		if Color.html_is_valid(saved_bg):
			theme_bg_hex = saved_bg
			RenderingServer.set_default_clear_color(Color.from_string(theme_bg_hex, Color(0.953, 0.961, 0.978, 1.0)))


func _save_settings() -> void:
	var f := FileAccess.open(SETTINGS_PATH, FileAccess.WRITE)
	if f != null:
		f.store_string(JSON.stringify({"lang": lang, "ui_scale": ui_scale, "theme_bg_hex": theme_bg_hex}))
		f.close()


func get_theme_bg_color() -> Color:
	return Color.from_string(theme_bg_hex, Color(0.953, 0.961, 0.978, 1.0))


func set_theme_bg_color(col: Color) -> void:
	theme_bg_hex = "#" + col.to_html(false).to_upper()
	RenderingServer.set_default_clear_color(col)
	_save_settings()
	theme_changed.emit()


func get_effective_ui_scale() -> float:
	if ui_scale >= 0.95:
		return ui_scale
	if DisplayServer.get_name() == "headless":
		return 1.0
	var scr: int = DisplayServer.window_get_current_screen()
	var dpi: int = DisplayServer.screen_get_dpi(scr)
	var sz: Vector2i = DisplayServer.screen_get_size(scr)
	var ratio: float = float(dpi) / 96.0 if dpi > 0 else 1.0
	if ratio >= 1.38 and sz.x >= 2200:
		return 1.5
	if ratio >= 1.12 or sz.x >= 2200:
		return 1.25
	return 1.0


func set_ui_scale(new_scale: float) -> void:
	ui_scale = new_scale
	_save_settings()


func _load_custom_blueprints() -> void:
	custom_blueprints = []
	if not FileAccess.file_exists(BLUEPRINTS_PATH):
		return
	var f := FileAccess.open(BLUEPRINTS_PATH, FileAccess.READ)
	if f == null:
		return
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	if typeof(parsed) == TYPE_ARRAY:
		for item_raw in parsed:
			if typeof(item_raw) == TYPE_DICTIONARY:
				var d: Dictionary = item_raw
				var raw_data: String = str(d.get("data", ""))
				if raw_data.begins_with("GTLBP1:"):
					custom_blueprints.append(d)


func _save_custom_blueprints() -> void:
	var f := FileAccess.open(BLUEPRINTS_PATH, FileAccess.WRITE)
	if f != null:
		f.store_string(JSON.stringify(custom_blueprints))
		f.close()


func add_custom_blueprint(bp_name: String, bp_data: String, bp_desc: String = "") -> Dictionary:
	var clean_data: String = bp_data.strip_edges()
	if not clean_data.begins_with("GTLBP1:"):
		return {}
	var parsed: Variant = JSON.parse_string(clean_data.substr(7))
	if typeof(parsed) != TYPE_DICTIONARY:
		return {}
	var parsed_dict: Dictionary = parsed
	var bp_nodes: Array = parsed_dict.get("nodes", [])
	var bp_wires: Array = parsed_dict.get("wires", [])
	if bp_nodes.is_empty():
		return {}
	var clean_name: String = bp_name.strip_edges()
	if clean_name == "":
		clean_name = ("カスタム設計図 #%d" if lang == "ja" else "自定义蓝图 #%d") % (custom_blueprints.size() + 1)
	var clean_desc: String = bp_desc.strip_edges()
	var dt_str: String = Time.get_datetime_string_from_system(false, true)
	var entry: Dictionary = {
		"id": "bp_%d_%d" % [Time.get_unix_time_from_system(), randi() % 100000],
		"name": clean_name,
		"desc": clean_desc,
		"data": clean_data,
		"node_count": bp_nodes.size(),
		"wire_count": bp_wires.size(),
		"created_at": dt_str,
	}
	custom_blueprints.insert(0, entry)
	_save_custom_blueprints()
	blueprints_changed.emit()
	return entry


func delete_custom_blueprint(bp_id: String) -> bool:
	for i in range(custom_blueprints.size()):
		var d: Dictionary = custom_blueprints[i]
		if str(d.get("id", "")) == bp_id:
			custom_blueprints.remove_at(i)
			_save_custom_blueprints()
			blueprints_changed.emit()
			return true
	return false


func get_custom_blueprint(bp_id: String) -> Dictionary:
	for item_raw in custom_blueprints:
		var d: Dictionary = item_raw
		if str(d.get("id", "")) == bp_id:
			return d
	return {}


func set_lang(new_lang: String) -> void:
	var target: String = "ja" if new_lang == "ja" else "zh"
	if lang == target:
		return
	lang = target
	_save_settings()
	language_changed.emit(lang)


func toggle_lang() -> void:
	set_lang("ja" if lang == "zh" else "zh")


func tr_ui(text: String) -> String:
	return GTI18n.tr_str(text, lang)


func _load_json(path: String) -> Variant:
	if not FileAccess.file_exists(path):
		push_warning("GTData: missing JSON file: " + path)
		return null
	var f := FileAccess.open(path, FileAccess.READ)
	if f == null:
		return null
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	f.close()
	return parsed


func _load_all() -> void:
	var db: Variant = _load_json("res://data/gtl_max16.json")
	if typeof(db) != TYPE_DICTIONARY:
		push_error("GTData: failed to parse res://data/gtl_max16.json")
		return

	items = db.get("items", [])
	for it in items:
		items_by_id[it["id"]] = it

	buildings = db.get("buildings", [])
	for b in buildings:
		buildings_by_id[b["id"]] = b

	recipes = db.get("recipes", [])
	for r in recipes:
		recipes_by_id[r["id"]] = r
		var mtype: String = str(r.get("machineType", ""))
		if not recipes_by_type.has(mtype):
			recipes_by_type[mtype] = []
		recipes_by_type[mtype].append(r)

		for out_id in r.get("output", {}).keys():
			if not producers_by_item.has(out_id):
				producers_by_item[out_id] = []
			producers_by_item[out_id].append(r)
		for ch in r.get("chance", []):
			var cid: String = str(ch.get("id", ""))
			if cid != "":
				if not producers_by_item.has(cid):
					producers_by_item[cid] = []
				if not producers_by_item[cid].has(r):
					producers_by_item[cid].append(r)
		for in_id in r.get("input", {}).keys():
			if not usages_by_item.has(in_id):
				usages_by_item[in_id] = []
			usages_by_item[in_id].append(r)

	techs = db.get("techs", [])
	for t in techs:
		techs_by_id[t["id"]] = t

	milestones = db.get("milestones", [])
	deposits = db.get("deposits", [])
	for d in deposits:
		deposits_by_id[d["id"]] = d
	coils = db.get("coils", [])
	for c in coils:
		coils_by_id[c["id"]] = c
	chapters = db.get("chapters", [])
	for ch in chapters:
		for q in ch.get("quests", []):
			quests_by_id[q["id"]] = q

	var mats: Variant = _load_json("res://data/materials_index.json")
	if typeof(mats) == TYPE_ARRAY:
		materials_index = mats
	var fls: Variant = _load_json("res://data/fluids_index.json")
	if typeof(fls) == TYPE_ARRAY:
		fluids_index = fls
	var trs: Variant = _load_json("res://data/tiers.json")
	if typeof(trs) == TYPE_ARRAY:
		tiers_index = trs


func item_name(id: String) -> String:
	if items_by_id.has(id):
		return tr_ui(str(items_by_id[id]["name"]))
	return id


func is_fluid(id: String) -> bool:
	if items_by_id.has(id):
		return bool(items_by_id[id].get("fluid", false))
	return id.begins_with("f_")


func building_name(id: String) -> String:
	if buildings_by_id.has(id):
		return tr_ui(str(buildings_by_id[id]["name"]))
	return id


func get_machine_recipes(building_id: String) -> Array:
	if not buildings_by_id.has(building_id):
		return []
	var b: Dictionary = buildings_by_id[building_id]
	var mtype: String = str(b.get("recipeType", ""))
	if mtype == "":
		return []
	var max_tier: int = int(b.get("maxTier", 0))
	var pool: Array = recipes_by_type.get(mtype, [])
	var out: Array = []
	for r in pool:
		if int(r.get("tier", 0)) <= max_tier:
			out.append(r)
	return out


func get_texture(res_path: String) -> Texture2D:
	if res_path == "":
		return null
	if _tex_cache.has(res_path):
		return _tex_cache[res_path]
	var tex: Texture2D = null
	if ResourceLoader.exists(res_path):
		var loaded: Resource = ResourceLoader.load(res_path)
		if loaded is Texture2D:
			tex = loaded
	if tex == null:
		var abs_path: String = ProjectSettings.globalize_path(res_path)
		if FileAccess.file_exists(abs_path):
			var img := Image.new()
			if img.load(abs_path) == OK:
				img.generate_mipmaps()
				tex = ImageTexture.create_from_image(img)
	_tex_cache[res_path] = tex
	return tex


func get_item_icon(id: String) -> Texture2D:
	if not items_by_id.has(id):
		return null
	return get_texture(str(items_by_id[id].get("icon", "")))


func get_item_tint(id: String) -> Color:
	if _tint_cache.has(id):
		return _tint_cache[id]
	var col: Color = Color.WHITE
	if items_by_id.has(id):
		var hx: String = str(items_by_id[id].get("tint", ""))
		if hx != "":
			col = Color.from_string(hx, Color.WHITE)
	_tint_cache[id] = col
	return col


func apply_item_icon_to_button(btn: Button, id: String) -> void:
	btn.icon = get_item_icon(id)
	var col: Color = get_item_tint(id)
	if col != Color.WHITE:
		btn.add_theme_color_override("icon_normal_color", col)
		btn.add_theme_color_override("icon_hover_color", col.lightened(0.12))
		btn.add_theme_color_override("icon_pressed_color", col)
		btn.add_theme_color_override("icon_focus_color", col)


func apply_item_icon_to_rect(icon_rect: TextureRect, id: String) -> void:
	icon_rect.texture = get_item_icon(id)
	icon_rect.modulate = get_item_tint(id)


func get_building_icon(id: String) -> Texture2D:
	if not buildings_by_id.has(id):
		return null
	return get_texture(str(buildings_by_id[id].get("icon", "")))


func get_ui_icon(icon_name: String) -> Texture2D:
	return get_texture("res://assets/icons/ui/%s.png" % icon_name)


func get_tech_icon(tech_id: String) -> Texture2D:
	if not techs_by_id.has(tech_id):
		return get_ui_icon("ui_tech")
	var p: String = str(techs_by_id[tech_id].get("icon", ""))
	if p != "":
		return get_texture(p)
	return get_ui_icon("ui_tech")


func get_buildings_unlocked_by_tech(tech_id: String) -> Array:
	var out: Array = []
	for b in buildings:
		var bid: String = str(b["id"])
		if bid == "belt" or bid == "pipe" or bid == "miner":
			continue
		if str(b.get("gate", "")) == tech_id:
			out.append(b)
	return out


func get_recipes_unlocked_by_tech(tech_id: String) -> Array:
	var out: Array = []
	for r in recipes:
		if str(r.get("gate", "")) == tech_id:
			out.append(r)
	return out


func format_qty(q: Dictionary) -> String:
	if q.is_empty():
		return tr_ui("无")
	var parts: PackedStringArray = []
	for k in q.keys():
		parts.append("%s ×%d" % [item_name(str(k)), int(q[k])])
	return " + ".join(parts)


func tier_name(t: int) -> String:
	var idx := clampi(t, 0, 30)
	if idx < tiers_index.size():
		return str(tiers_index[idx].get("name", "T%d" % idx))
	if idx <= 14:
		var names := ["ULV", "LV", "MV", "HV", "EV", "IV", "LuV", "ZPM", "UV", "UHV", "UEV", "UIV", "UXV", "OpV", "MAX"]
		return names[idx]
	return "MAX+%d" % (idx - 14)


func tier_voltage(t: int) -> float:
	var idx := clampi(t, 0, 30)
	return 8.0 * pow(4.0, float(idx))


func tier_color(t: int) -> Color:
	var idx := clampi(t, 0, 30)
	match idx:
		0: return Color(0.68, 0.52, 0.34) # ULV Bronze
		1: return Color(0.55, 0.78, 0.96) # LV Steel-Blue
		2: return Color(0.32, 0.88, 0.98) # MV Cyan
		3: return Color(0.98, 0.78, 0.24) # HV Gold
		4: return Color(0.76, 0.45, 0.98) # EV Purple
		5: return Color(0.45, 0.56, 1.00) # IV Indigo
		6: return Color(0.96, 0.45, 0.86) # LuV Magenta
		7: return Color(1.00, 0.46, 0.44) # ZPM Coral
		8: return Color(0.28, 0.94, 0.84) # UV Teal
		9: return Color(0.98, 0.30, 0.42) # UHV Crimson
		10: return Color(0.56, 0.98, 0.36) # UEV Lime
		11: return Color(0.30, 0.96, 0.64) # UIV Emerald
		12: return Color(1.00, 0.76, 0.26) # UXV Solar Amber
		13: return Color(0.44, 0.66, 1.00) # OpV Royal Blue
		14: return Color(1.00, 0.42, 0.42) # MAX Crimson-White
		_:
			# MAX+1 .. MAX+16 cosmic prismatic spectrum
			var h := fmod(0.86 + float(idx - 15) * 0.062, 1.0)
			return Color.from_hsv(h, 0.62 if idx < 30 else 0.15, 1.0)


func format_eu(val: float) -> String:
	var a := absf(val)
	if a >= 1e18:
		return "%.2fE" % (val / 1e18)
	if a >= 1e15:
		return "%.2fP" % (val / 1e15)
	if a >= 1e12:
		return "%.2fT" % (val / 1e12)
	if a >= 1e9:
		return "%.2fG" % (val / 1e9)
	if a >= 1e6:
		return "%.2fM" % (val / 1e6)
	if a >= 1e3:
		return "%.1fk" % (val / 1e3)
	return "%d" % int(round(val))


func get_coil_temp(coil_id: String) -> int:
	if coils_by_id.has(coil_id):
		return int(coils_by_id[coil_id].get("temp", 0))
	return 0
