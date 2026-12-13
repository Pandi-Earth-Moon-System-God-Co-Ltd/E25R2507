extends RefCounted
## Bright, soft-white Q-bouncy tactile theme for GTL Infinity Industry.
## Clean alabaster drafting paper + milky-white rounded cushion cards + springy micro-animations.

# Core Surfaces (bright, airy, soft off-white & milky cards)
const BG_CANVAS := Color(0.953, 0.961, 0.978, 1.0)         # Soft bright blueprint paper (#F3F5FA)
const BG_PANEL := Color(1.000, 1.000, 1.000, 0.97)          # Crisp milky-white floating panel
const BG_PANEL_ALT := Color(0.980, 0.986, 0.996, 0.98)      # Subtle cool-white surface
const BG_HEADER := Color(1.000, 1.000, 1.000, 0.98)         # Clean porcelain header bar
const BG_RECESSED := Color(0.929, 0.945, 0.969, 1.0)        # Soft cloud-mist recessed well
const BG_CARD := Color(0.988, 0.992, 0.998, 0.99)           # Bright cushioned card
const BG_CARD_HOVER := Color(0.945, 0.965, 0.992, 1.0)      # Gentle sky hover tint

# Borders (clean, soft pill outlines)
const BORDER_SUBTLE := Color(0.855, 0.886, 0.925, 0.95)
const BORDER_NORMAL := Color(0.765, 0.812, 0.875, 1.0)
const BORDER_STRONG := Color(0.620, 0.690, 0.785, 1.0)

# Cheerful, crisp industrial-pastel accents (high contrast on white)
const ACCENT_AMBER := Color(0.930, 0.585, 0.140, 1.0)       # Warm tangerine-amber
const ACCENT_AMBER_DIM := Color(0.840, 0.560, 0.195, 0.95)
const ACCENT_AMBER_BG := Color(1.000, 0.955, 0.865, 1.0)    # Soft buttercream highlight
const ACCENT_STEEL := Color(0.220, 0.515, 0.835, 1.0)       # Crisp sky-cobalt
const ACCENT_OK := Color(0.165, 0.655, 0.395, 1.0)          # Fresh mint-emerald
const ACCENT_OK_BG := Color(0.895, 0.976, 0.928, 1.0)
const ACCENT_WARN := Color(0.875, 0.510, 0.115, 1.0)
const ACCENT_DANGER := Color(0.865, 0.295, 0.285, 1.0)      # Coral red
const ACCENT_DANGER_BG := Color(0.995, 0.915, 0.912, 1.0)

# Typography (crisp dark slate ink for maximum clarity on white cards)
const TEXT_PRIMARY := Color(0.125, 0.160, 0.215, 1.0)
const TEXT_SECONDARY := Color(0.305, 0.365, 0.455, 1.0)
const TEXT_MUTED := Color(0.475, 0.535, 0.625, 1.0)
const TEXT_AMBER := Color(0.760, 0.435, 0.045, 1.0)

static var _cached_theme: Theme = null
static var _cached_font: Font = null


static func get_ui_font() -> Font:
	if _cached_font == null:
		var sf := SystemFont.new()
		sf.font_names = PackedStringArray(["Microsoft YaHei UI", "Yu Gothic UI", "Meiryo UI", "PingFang SC", "Noto Sans CJK SC", "Microsoft YaHei", "Meiryo", "Segoe UI", "Sans-Serif"])
		sf.antialiasing = TextServer.FONT_ANTIALIASING_GRAY
		sf.hinting = TextServer.HINTING_LIGHT
		sf.subpixel_positioning = TextServer.SUBPIXEL_POSITIONING_AUTO
		sf.oversampling = 0.0
		_cached_font = sf
	return _cached_font


static func get_theme() -> Theme:
	if _cached_theme == null:
		_cached_theme = _build_theme()
	return _cached_theme


static func get_canvas_bg() -> Color:
	if Engine.get_main_loop() != null:
		var tree := Engine.get_main_loop() as SceneTree
		if tree != null and tree.root != null:
			var gtd := tree.root.get_node_or_null("GTData")
			if gtd != null and gtd.has_method("get_theme_bg_color"):
				var c_raw: Variant = gtd.call("get_theme_bg_color")
				if typeof(c_raw) == TYPE_COLOR:
					return c_raw
	return BG_CANVAS


static func is_dark_bg(col: Color) -> bool:
	return col.get_luminance() < 0.42


static func get_grid_color(bg: Color, alpha: float) -> Color:
	if is_dark_bg(bg):
		var c := bg.lightened(0.22)
		return Color(c.r, c.g, c.b, alpha)
	var d := bg.darkened(0.16)
	return Color(d.r, d.g, d.b, alpha)


static func panel_box(
	bg: Color = BG_PANEL,
	border: Color = BORDER_NORMAL,
	bw: int = 2,
	pad_h: int = 10,
	pad_v: int = 10,
	radius: int = 12
) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.border_color = border
	s.set_border_width_all(bw)
	s.set_corner_radius_all(radius)
	s.corner_detail = 8
	s.anti_aliasing = true
	s.anti_aliasing_size = 1.0
	if bg.a > 0.2:
		s.shadow_color = Color(0.12, 0.18, 0.28, 0.10)
		s.shadow_size = 8
		s.shadow_offset = Vector2(0, 3)
	s.content_margin_left = pad_h
	s.content_margin_right = pad_h
	s.content_margin_top = pad_v
	s.content_margin_bottom = pad_v
	return s


static func recessed_box(pad_h: int = 8, pad_v: int = 7, border: Color = BORDER_SUBTLE) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = BG_RECESSED
	s.border_color = border
	s.set_border_width_all(1)
	s.set_corner_radius_all(10)
	s.corner_detail = 8
	s.anti_aliasing = true
	s.content_margin_left = pad_h
	s.content_margin_right = pad_h
	s.content_margin_top = pad_v
	s.content_margin_bottom = pad_v
	return s


static func button_box(
	bg: Color,
	border: Color,
	bw: int = 1,
	pad_h: int = 10,
	pad_v: int = 5,
	radius: int = 9,
	cushion_bottom: int = 3
) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.border_color = border
	s.border_width_left = bw
	s.border_width_right = bw
	s.border_width_top = bw
	s.border_width_bottom = maxi(bw, cushion_bottom) if bw > 0 else 0
	s.set_corner_radius_all(radius)
	s.corner_detail = 8
	s.anti_aliasing = true
	s.content_margin_left = pad_h
	s.content_margin_right = pad_h
	s.content_margin_top = pad_v
	s.content_margin_bottom = pad_v
	return s


static func apply_button_variant(btn: Button, variant: String = "neutral") -> void:
	if btn == null:
		return
	var bg := Color(0.978, 0.984, 0.994, 1.0)
	var bg_h := Color(0.935, 0.960, 0.992, 1.0)
	var bg_p := Color(0.895, 0.928, 0.972, 1.0)
	var bd := BORDER_NORMAL
	var bd_h := BORDER_STRONG
	var fg := TEXT_PRIMARY

	if variant == "primary" or variant == "active":
		bg = ACCENT_AMBER_BG
		bg_h = Color(1.000, 0.920, 0.770, 1.0)
		bg_p = Color(0.985, 0.875, 0.680, 1.0)
		bd = ACCENT_AMBER
		bd_h = Color(0.86, 0.50, 0.08, 1.0)
		fg = TEXT_AMBER
	elif variant == "success":
		bg = ACCENT_OK_BG
		bg_h = Color(0.825, 0.955, 0.880, 1.0)
		bg_p = Color(0.750, 0.925, 0.830, 1.0)
		bd = ACCENT_OK
		bd_h = Color(0.11, 0.54, 0.31, 1.0)
		fg = Color(0.085, 0.445, 0.250, 1.0)
	elif variant == "danger":
		bg = ACCENT_DANGER_BG
		bg_h = Color(0.990, 0.855, 0.850, 1.0)
		bg_p = Color(0.975, 0.790, 0.785, 1.0)
		bd = ACCENT_DANGER
		bd_h = Color(0.76, 0.21, 0.20, 1.0)
		fg = Color(0.740, 0.175, 0.170, 1.0)
	elif variant == "steel":
		bg = Color(0.915, 0.958, 1.000, 1.0)
		bg_h = Color(0.845, 0.925, 0.995, 1.0)
		bg_p = Color(0.775, 0.885, 0.985, 1.0)
		bd = ACCENT_STEEL
		bd_h = Color(0.15, 0.42, 0.74, 1.0)
		fg = Color(0.115, 0.375, 0.665, 1.0)
	elif variant == "ghost":
		bg = Color(0, 0, 0, 0)
		bg_h = Color(0.88, 0.91, 0.96, 0.70)
		bg_p = Color(0.82, 0.87, 0.94, 0.85)
		bd = Color(0, 0, 0, 0)
		bd_h = BORDER_SUBTLE
		fg = TEXT_SECONDARY

	var bw := 0 if variant == "ghost" else 1
	var cush := 0 if variant == "ghost" else 3
	btn.add_theme_stylebox_override("normal", button_box(bg, bd, bw, 9, 4, 9, cush))
	btn.add_theme_stylebox_override("hover", button_box(bg_h, bd_h, bw, 9, 4, 9, cush))
	btn.add_theme_stylebox_override("pressed", button_box(bg_p, bd, bw, 9, 5, 9, 1 if bw > 0 else 0))
	btn.add_theme_stylebox_override("focus", button_box(bg_h, ACCENT_AMBER, 1, 9, 4, 9, cush))
	btn.add_theme_color_override("font_color", fg)
	btn.add_theme_color_override("font_hover_color", fg.darkened(0.15))
	btn.add_theme_color_override("font_pressed_color", fg)
	btn.add_theme_color_override("font_focus_color", fg)


static func pop_in(ctrl: Control, dur: float = 0.22) -> void:
	if ctrl == null or not is_instance_valid(ctrl):
		return
	ctrl.pivot_offset = ctrl.size * 0.5
	ctrl.modulate.a = 0.0
	ctrl.scale = Vector2(0.93, 0.93)
	var tw := ctrl.create_tween().set_parallel(true)
	tw.tween_property(ctrl, "modulate:a", 1.0, dur * 0.72).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	tw.tween_property(ctrl, "scale", Vector2.ONE, dur).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)


static func bounce_click(ctrl: Control) -> void:
	if ctrl == null or not is_instance_valid(ctrl):
		return
	ctrl.pivot_offset = ctrl.size * 0.5
	var tw := ctrl.create_tween()
	tw.tween_property(ctrl, "scale", Vector2(0.94, 0.92), 0.06).set_ease(Tween.EASE_OUT)
	tw.tween_property(ctrl, "scale", Vector2(1.04, 1.04), 0.09).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	tw.tween_property(ctrl, "scale", Vector2.ONE, 0.09).set_ease(Tween.EASE_OUT)


static func apply_clip(ctrl: Control) -> void:
	if ctrl is Button:
		var b := ctrl as Button
		b.clip_text = true
		b.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	elif ctrl is Label:
		var l := ctrl as Label
		l.clip_text = true
		l.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS


static func _build_theme() -> Theme:
	var t := Theme.new()
	t.default_font = get_ui_font()
	t.default_font_size = 14

	# PanelContainer (soft milky-white rounded card with gentle lift shadow)
	t.set_stylebox("panel", "PanelContainer", panel_box(BG_PANEL, BORDER_NORMAL, 2, 10, 10, 12))

	# Label
	t.set_color("font_color", "Label", TEXT_PRIMARY)

	# Button (tactile rounded cushion keycap)
	var b_norm := button_box(Color(0.978, 0.984, 0.994, 1.0), BORDER_NORMAL, 1, 9, 4, 9, 3)
	var b_hov := button_box(Color(0.935, 0.960, 0.992, 1.0), BORDER_STRONG, 1, 9, 4, 9, 3)
	var b_prs := button_box(Color(0.890, 0.925, 0.972, 1.0), ACCENT_AMBER, 1, 9, 5, 9, 1)
	var b_dis := button_box(Color(0.940, 0.948, 0.962, 0.85), BORDER_SUBTLE, 1, 9, 4, 9, 1)
	var b_foc := button_box(Color(0.955, 0.975, 1.000, 1.0), ACCENT_AMBER, 1, 9, 4, 9, 3)

	for type_name in ["Button", "OptionButton", "MenuButton"]:
		t.set_stylebox("normal", type_name, b_norm)
		t.set_stylebox("hover", type_name, b_hov)
		t.set_stylebox("pressed", type_name, b_prs)
		t.set_stylebox("disabled", type_name, b_dis)
		t.set_stylebox("focus", type_name, b_foc)
		t.set_color("font_color", type_name, TEXT_PRIMARY)
		t.set_color("font_hover_color", type_name, Color(0.05, 0.08, 0.14, 1.0))
		t.set_color("font_pressed_color", type_name, TEXT_AMBER)
		t.set_color("font_disabled_color", type_name, TEXT_MUTED)
		t.set_color("font_focus_color", type_name, TEXT_PRIMARY)

	# PopupMenu
	t.set_stylebox("panel", "PopupMenu", panel_box(BG_PANEL, BORDER_STRONG, 2, 8, 8, 10))
	t.set_stylebox("hover", "PopupMenu", button_box(ACCENT_AMBER_BG, ACCENT_AMBER, 1, 8, 4, 7, 1))
	t.set_color("font_color", "PopupMenu", TEXT_PRIMARY)
	t.set_color("font_hover_color", "PopupMenu", TEXT_AMBER)
	t.set_color("font_disabled_color", "PopupMenu", TEXT_MUTED)

	# LineEdit
	var le_norm := button_box(Color(1.0, 1.0, 1.0, 1.0), BORDER_NORMAL, 1, 9, 5, 9, 2)
	var le_foc := button_box(Color(1.0, 1.0, 1.0, 1.0), ACCENT_AMBER, 2, 9, 5, 9, 2)
	t.set_stylebox("normal", "LineEdit", le_norm)
	t.set_stylebox("focus", "LineEdit", le_foc)
	t.set_color("font_color", "LineEdit", TEXT_PRIMARY)
	t.set_color("font_placeholder_color", "LineEdit", TEXT_MUTED)
	t.set_color("caret_color", "LineEdit", ACCENT_AMBER)
	t.set_color("selection_color", "LineEdit", Color(0.93, 0.59, 0.14, 0.25))

	# ProgressBar (soft rounded pill bar)
	var pb_bg := StyleBoxFlat.new()
	pb_bg.bg_color = Color(0.895, 0.918, 0.952, 1.0)
	pb_bg.border_color = BORDER_SUBTLE
	pb_bg.set_border_width_all(1)
	pb_bg.set_corner_radius_all(6)
	var pb_fill := StyleBoxFlat.new()
	pb_fill.bg_color = ACCENT_AMBER
	pb_fill.set_corner_radius_all(5)
	t.set_stylebox("background", "ProgressBar", pb_bg)
	t.set_stylebox("fill", "ProgressBar", pb_fill)

	# Separators
	var hsep := StyleBoxLine.new()
	hsep.color = BORDER_SUBTLE
	hsep.thickness = 1
	t.set_stylebox("separator", "HSeparator", hsep)
	var vsep := StyleBoxLine.new()
	vsep.color = BORDER_SUBTLE
	vsep.thickness = 1
	vsep.vertical = true
	t.set_stylebox("separator", "VSeparator", vsep)

	# ScrollBars (soft rounded pill thumbs)
	var sb_track := StyleBoxFlat.new()
	sb_track.bg_color = Color(0.90, 0.92, 0.96, 0.70)
	sb_track.set_corner_radius_all(4)
	sb_track.set_content_margin_all(2)
	var sb_grab := StyleBoxFlat.new()
	sb_grab.bg_color = Color(0.68, 0.74, 0.83, 0.90)
	sb_grab.set_corner_radius_all(5)
	var sb_grab_h := StyleBoxFlat.new()
	sb_grab_h.bg_color = Color(0.52, 0.60, 0.72, 0.98)
	sb_grab_h.set_corner_radius_all(5)
	for sb_type in ["VScrollBar", "HScrollBar"]:
		t.set_stylebox("scroll", sb_type, sb_track)
		t.set_stylebox("grabber", sb_type, sb_grab)
		t.set_stylebox("grabber_highlight", sb_type, sb_grab_h)
		t.set_stylebox("grabber_pressed", sb_type, sb_grab_h)

	# Tooltips
	t.set_stylebox("panel", "TooltipPanel", panel_box(Color(1.0, 1.0, 1.0, 0.98), BORDER_STRONG, 2, 10, 7, 10))
	t.set_color("font_color", "TooltipLabel", TEXT_PRIMARY)

	return t
