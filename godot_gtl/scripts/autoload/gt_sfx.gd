extends Node
## Zero-Asset Procedural Industrial Sound Synthesizer (Godot 4.8 AudioStreamWAV).
## Generates crisp, non-intrusive factory chimes/clicks in memory with zero external audio files.

var muted: bool = false
var _streams: Dictionary = {}
var _players: Array = []
var _next_player: int = 0


func _ready() -> void:
	for _i in range(4):
		var p := AudioStreamPlayer.new()
		p.volume_db = -10.0
		add_child(p)
		_players.append(p)
	_streams["click"] = _make_tone(640.0, 520.0, 0.045, 0.25)
	_streams["place"] = _make_chord([330.0, 495.0], 0.09, 0.30)
	_streams["dismantle"] = _make_tone(280.0, 140.0, 0.11, 0.30)
	_streams["wire"] = _make_tone(520.0, 780.0, 0.075, 0.24)
	_streams["research"] = _make_arpeggio([523.25, 659.25, 783.99, 1046.5], 0.065, 0.28)
	_streams["quest"] = _make_arpeggio([587.33, 880.0, 1174.66], 0.06, 0.28)


func play_sfx(sfx_name: String) -> void:
	if muted or not _streams.has(sfx_name) or _players.is_empty():
		return
	var p: AudioStreamPlayer = _players[_next_player]
	_next_player = (_next_player + 1) % _players.size()
	p.stream = _streams[sfx_name]
	p.play()


func _make_wav(samples: PackedByteArray, mix_rate: int = 22050) -> AudioStreamWAV:
	var wav := AudioStreamWAV.new()
	wav.format = AudioStreamWAV.FORMAT_16_BITS
	wav.mix_rate = mix_rate
	wav.stereo = false
	wav.data = samples
	return wav


func _write_i16(buf: PackedByteArray, idx: int, val: float) -> void:
	var iv: int = clampi(int(round(val * 32767.0)), -32768, 32767)
	buf[idx * 2] = iv & 0xFF
	buf[idx * 2 + 1] = (iv >> 8) & 0xFF


func _make_tone(f0: float, f1: float, dur: float, amp: float) -> AudioStreamWAV:
	var rate := 22050
	var count := int(dur * float(rate))
	var buf := PackedByteArray()
	buf.resize(count * 2)
	var phase := 0.0
	for i in range(count):
		var t: float = float(i) / float(maxi(1, count - 1))
		var freq: float = lerpf(f0, f1, t)
		phase += TAU * freq / float(rate)
		var env: float = minf(1.0, t * 18.0) * pow(1.0 - t, 1.6)
		_write_i16(buf, i, sin(phase) * env * amp)
	return _make_wav(buf, rate)


func _make_chord(freqs: Array, dur: float, amp: float) -> AudioStreamWAV:
	var rate := 22050
	var count := int(dur * float(rate))
	var buf := PackedByteArray()
	buf.resize(count * 2)
	var scale: float = amp / float(maxi(1, freqs.size()))
	for i in range(count):
		var t: float = float(i) / float(maxi(1, count - 1))
		var env: float = minf(1.0, t * 22.0) * pow(1.0 - t, 1.8)
		var s := 0.0
		for f_raw in freqs:
			var f: float = float(f_raw)
			s += sin(TAU * f * float(i) / float(rate))
		_write_i16(buf, i, s * scale * env)
	return _make_wav(buf, rate)


func _make_arpeggio(freqs: Array, note_dur: float, amp: float) -> AudioStreamWAV:
	var rate := 22050
	var per := int(note_dur * float(rate))
	var total := per * freqs.size()
	var buf := PackedByteArray()
	buf.resize(total * 2)
	for n in range(freqs.size()):
		var f: float = float(freqs[n])
		for j in range(per):
			var t: float = float(j) / float(maxi(1, per - 1))
			var env: float = minf(1.0, t * 20.0) * pow(1.0 - t, 1.4)
			var idx := n * per + j
			_write_i16(buf, idx, sin(TAU * f * float(j) / float(rate)) * env * amp)
	return _make_wav(buf, rate)
