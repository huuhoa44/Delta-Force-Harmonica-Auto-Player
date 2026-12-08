# -*- coding: utf-8 -*-
"""Delta Force Harmonica Auto Player | Credit: huuhoa43

Reads all mappings, settings and song events from config.json next to this file.
If config.json is missing, the built-in default config is recreated automatically.
Supports direct MIDI (.mid/.midi) import via drag-and-drop onto the script/.exe.
"""

import base64
import ctypes
import json
import os
import struct
import sys
import threading
import time
import zlib
from pathlib import Path

APP_NAME = "Delta Force Harmonica Auto Player"
APP_VERSION = "1.1.0"
CREDIT = "huuhoa43"
RELEASE_URL = "https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases"

_DEFAULT_CONFIG_B64 = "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"

# Semitone offset (0..11 within an octave) -> (note_number, needs_middle_mouse)
_DEGREE_TO_NOTE = {
    0: ("1", False),
    1: ("1", True),
    2: ("2", False),
    3: ("2", True),
    4: ("3", False),
    5: ("4", False),
    6: ("4", True),
    7: ("5", False),
    8: ("5", True),
    9: ("6", False),
    10: ("6", True),
    11: ("7", False),
}
_MIN_OFFSET = -12
_MAX_OFFSET = 25
_RETRIGGER_GAP_SECONDS = 0.014


def configure_utf8_console():
    """Force UTF-8 codepage on Windows consoles so Vietnamese/CJK song titles never crash print()."""
    if os.name == "nt":
        try:
            ctypes.windll.kernel32.SetConsoleOutputCP(65001)
            ctypes.windll.kernel32.SetConsoleCP(65001)
            ctypes.windll.kernel32.SetConsoleTitleW(f"{APP_NAME} v{APP_VERSION} | Credit: {CREDIT}")
        except Exception:
            pass
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


configure_utf8_console()


def pause_before_exit():
    """Keep the console window open on fatal startup errors when double-clicked."""
    if getattr(sys, "frozen", False) or (sys.stdin is not None and sys.stdin.isatty()):
        try:
            input("\nNhấn Enter để đóng cửa sổ...")
        except EOFError:
            pass


try:
    import pydirectinput
    from pynput.keyboard import Key, Listener
except ModuleNotFoundError as exc:
    missing = exc.name or "a required package"
    print(f"Thiếu thư viện: {missing}")
    print("Cài thư viện bằng lệnh: python -m pip install pydirectinput pynput")
    pause_before_exit()
    raise SystemExit(1)


def get_app_dir():
    """Return the folder beside the .py file or packaged .exe."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


APP_DIR = get_app_dir()
CONFIG_PATH = APP_DIR / "config.json"


# ---------------------------------------------------------------------------
# Windows helpers (Admin check & Foreground window guard via stdlib ctypes)
# ---------------------------------------------------------------------------
def is_user_admin():
    if os.name != "nt":
        return True
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def get_foreground_hwnd():
    if os.name != "nt":
        return 0
    try:
        return int(ctypes.windll.user32.GetForegroundWindow())
    except Exception:
        return 0


def get_console_hwnd():
    if os.name != "nt":
        return 0
    try:
        return int(ctypes.windll.kernel32.GetConsoleWindow())
    except Exception:
        return 0


def get_window_title(hwnd):
    if os.name != "nt" or not hwnd:
        return ""
    try:
        length = int(ctypes.windll.user32.GetWindowTextLengthW(hwnd))
        if length <= 0:
            return ""
        buf = ctypes.create_unicode_buffer(length + 1)
        ctypes.windll.user32.GetWindowTextW(hwnd, buf, length + 1)
        return buf.value
    except Exception:
        return ""


# ---------------------------------------------------------------------------
# Configuration loading, validation & hot-reload
# ---------------------------------------------------------------------------
def parse_hotkey(name):
    """Convert F8/ESC/SPACE or a single printable character to a key token."""
    label = str(name).strip().upper()
    aliases = {"ESC": "esc", "ESCAPE": "esc", "SPACE": "space", "ENTER": "enter", "TAB": "tab"}
    key_name = aliases.get(label, label.lower())
    if len(label) == 1 and label.isprintable():
        return label.lower()
    if hasattr(Key, key_name):
        return getattr(Key, key_name)
    raise ValueError(f"Hotkey không hỗ trợ: {name}. Dùng F1-F12, ESC, SPACE, ENTER, TAB hoặc 1 ký tự.")


def resolve_hotkeys_dict(hotkeys_cfg):
    """Return normalized hotkey names with backward-compatible optional prev_song."""
    resolved = {}
    for action in ("play_pause", "next_song", "exit"):
        if action not in hotkeys_cfg:
            raise ValueError(f"Thiếu hotkeys.{action} trong config.json.")
        resolved[action] = str(hotkeys_cfg[action]).strip()

    prev_val = hotkeys_cfg.get("prev_song")
    if prev_val is None:
        used_upper = {v.upper() for v in resolved.values()}
        if "F6" not in used_upper:
            resolved["prev_song"] = "F6"
    elif str(prev_val).strip():
        resolved["prev_song"] = str(prev_val).strip()

    for value in resolved.values():
        parse_hotkey(value)

    normalized = [v.upper() for v in resolved.values()]
    if len(set(normalized)) != len(normalized):
        raise ValueError("Các hotkey trong config.json không được trùng nhau.")
    return resolved


def validate_config(data):
    if not isinstance(data, dict):
        raise ValueError("Cấu hình gốc phải là JSON object.")
    if data.get("schema_version") != 1:
        raise ValueError("schema_version không được hỗ trợ. Hãy dùng config.json đi kèm bản này.")

    settings = data.get("settings")
    if not isinstance(settings, dict):
        raise ValueError("Thiếu object settings trong config.json.")
    speed = float(settings.get("speed_multiplier", 1.0))
    delay = float(settings.get("startup_delay_seconds", 1.0))
    pause = float(settings.get("pydirectinput_pause_seconds", 0.001))
    if speed <= 0 or speed > 10:
        raise ValueError("settings.speed_multiplier phải lớn hơn 0 và không quá 10.")
    if delay < 0 or delay > 30:
        raise ValueError("settings.startup_delay_seconds phải nằm trong khoảng 0..30.")
    if pause < 0 or pause > 1:
        raise ValueError("settings.pydirectinput_pause_seconds phải nằm trong khoảng 0..1.")

    hotkeys = data.get("hotkeys")
    if not isinstance(hotkeys, dict):
        raise ValueError("Thiếu object hotkeys trong config.json.")
    resolve_hotkeys_dict(hotkeys)

    note_map = data.get("note_map")
    if not isinstance(note_map, dict) or not note_map:
        raise ValueError("note_map phải là object không rỗng.")
    if any(not isinstance(k, str) or not isinstance(v, str) or not v for k, v in note_map.items()):
        raise ValueError("Mỗi giá trị trong note_map phải là tên phím dạng chuỗi.")
    valid_direct_keys = {str(v).lower() for v in note_map.values()}

    mouse_map = data.get("mouse_map")
    if not isinstance(mouse_map, dict):
        raise ValueError("mouse_map phải là object.")
    normalized_mouse_keys = set()
    for label, button in mouse_map.items():
        upper_label = str(label).upper()
        if upper_label not in ("LEFT", "MIDDLE", "RIGHT") or str(button).lower() not in ("left", "middle", "right"):
            raise ValueError(f"Mouse mapping không hợp lệ: {label}: {button}")
        normalized_mouse_keys.add(upper_label)

    songs = data.get("songs")
    if not isinstance(songs, dict) or not songs:
        raise ValueError("songs phải có ít nhất một bài nhạc.")
    for title, events in songs.items():
        if not isinstance(title, str) or not title:
            raise ValueError("Tên bài hát phải là chuỗi không rỗng.")
        if not isinstance(events, list) or not events:
            raise ValueError(f"Bài '{title}' chưa có event nào.")
        for index, event in enumerate(events, start=1):
            if not isinstance(event, list) or len(event) != 4:
                raise ValueError(f"{title}, event {index}: phải có dạng [note, hold, gap, mouse_buttons].")
            note, hold, gap, buttons = event
            if not isinstance(note, str) or not note.strip():
                raise ValueError(f"{title}, event {index}: note phải là chuỗi không rỗng.")
            is_rest = note.upper() == "REST"
            if not is_rest and note not in note_map and note.lower() not in valid_direct_keys:
                raise ValueError(f"{title}, event {index}: nốt '{note}' không có trong note_map.")
            try:
                hold, gap = float(hold), float(gap)
            except (TypeError, ValueError) as exc:
                raise ValueError(f"{title}, event {index}: hold/gap phải là số.") from exc
            if hold < 0 or gap < 0:
                raise ValueError(f"{title}, event {index}: hold/gap không thể âm.")
            if not isinstance(buttons, list):
                raise ValueError(f"{title}, event {index}: mouse_buttons phải là danh sách.")
            for button in buttons:
                if str(button).upper() not in normalized_mouse_keys:
                    raise ValueError(f"{title}, event {index}: nút chuột '{button}' chưa có trong mouse_map.")
            if is_rest and buttons:
                raise ValueError(f"{title}, event {index}: REST không được kèm chuột.")


def ensure_config_exists(config_path=CONFIG_PATH):
    if not config_path.exists():
        try:
            raw = zlib.decompress(base64.b64decode(_DEFAULT_CONFIG_B64)).decode("utf-8")
            config_path.write_text(raw, encoding="utf-8")
            print(f"Đã tạo config mặc định tại: {config_path}")
        except Exception as exc:
            raise RuntimeError(f"Không thể tạo config.json: {exc}") from exc


def load_config_file(config_path=CONFIG_PATH):
    ensure_config_exists(config_path)
    try:
        with config_path.open("r", encoding="utf-8-sig") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            f"config.json bị sai định dạng JSON (dòng {exc.lineno}, cột {exc.colno}). "
            "Sửa lại dấu phẩy/dấu ngoặc hoặc khôi phục config.json mẫu."
        ) from exc
    except OSError as exc:
        raise RuntimeError(f"Không đọc được config.json: {exc}") from exc

    validate_config(data)
    return data


# ---------------------------------------------------------------------------
# Pure-stdlib Standard MIDI File (.mid/.midi) -> Harmonica JSON converter
# ---------------------------------------------------------------------------
def _read_vlq(buf, pos):
    value = 0
    while True:
        if pos >= len(buf):
            raise ValueError("File MIDI bị cắt cụt khi đọc Variable-Length Quantity.")
        byte = buf[pos]
        pos += 1
        value = (value << 7) | (byte & 0x7F)
        if not (byte & 0x80):
            return value, pos


def offset_to_harmonica(offset):
    """Map semitone offset relative to middle-octave C (0) into (note, modifiers)."""
    while offset < _MIN_OFFSET:
        offset += 12
    while offset > _MAX_OFFSET:
        offset -= 12

    if offset == 12:
        return "8", []
    if offset == 13:
        return "8", ["MIDDLE"]
    if offset == 24:
        return "8", ["RIGHT"]
    if offset == 25:
        return "8", ["RIGHT", "MIDDLE"]

    modifiers = []
    if offset < 0:
        modifiers.append("LEFT")
        degree = offset + 12
    elif offset >= 12:
        modifiers.append("RIGHT")
        degree = offset - 12
    else:
        degree = offset

    note, needs_middle = _DEGREE_TO_NOTE[degree]
    if needs_middle:
        modifiers.append("MIDDLE")
    return note, modifiers


def choose_best_transpose(pitches):
    """Pick semitone shift maximizing playable notes while preferring octave shifts."""
    if not pitches:
        return 0
    best_key = None
    best_shift = 0
    for shift in range(-36, 37):
        in_range = 0
        mid_octave = 0
        natural_count = 0
        for p in pitches:
            off = p + shift - 60
            if _MIN_OFFSET <= off <= _MAX_OFFSET:
                in_range += 1
                if 0 <= off <= 12:
                    mid_octave += 1
                deg = (off + 120) % 12
                if not _DEGREE_TO_NOTE[deg][1]:
                    natural_count += 1
        is_octave_shift = 1 if (shift % 12 == 0) else 0
        score = (in_range, is_octave_shift, mid_octave, natural_count, -abs(shift))
        if best_key is None or score > best_key:
            best_key = score
            best_shift = shift
    return best_shift


def midi_bytes_to_events(raw_bytes):
    """Parse a Standard MIDI File into Harmonica [note, hold, gap, modifiers] events."""
    if len(raw_bytes) < 14 or raw_bytes[:4] != b"MThd":
        raise ValueError("Không phải file MIDI hợp lệ (thiếu header MThd).")
    hdr_len, _fmt, num_tracks, division = struct.unpack(">IHHH", raw_bytes[4:14])
    if division & 0x8000 or division == 0:
        raise ValueError("Không hỗ trợ định dạng SMPTE timecode trong MIDI.")
    ticks_per_beat = division
    pos = 8 + hdr_len

    tempo_changes = [(0, 500_000)]  # (tick, microseconds_per_beat)
    track_notes = []  # list of lists of (start_tick, end_tick, pitch)

    for _ in range(num_tracks):
        if pos + 8 > len(raw_bytes):
            break
        chunk_id, chunk_len = struct.unpack(">4sI", raw_bytes[pos : pos + 8])
        pos += 8
        end = min(len(raw_bytes), pos + chunk_len)
        if chunk_id != b"MTrk":
            pos = end
            continue

        tick = 0
        running_status = 0
        active = {}  # (channel, pitch) -> [start_tick, ...]
        finished = {}  # channel -> [(start_tick, end_tick, pitch), ...]

        while pos < end:
            delta, pos = _read_vlq(raw_bytes, pos)
            tick += delta
            if pos >= end:
                break
            first = raw_bytes[pos]
            if first >= 0x80:
                pos += 1
                if first == 0xFF:
                    if pos >= end:
                        break
                    meta_type = raw_bytes[pos]
                    pos += 1
                    length, pos = _read_vlq(raw_bytes, pos)
                    payload = raw_bytes[pos : pos + length]
                    pos += length
                    if meta_type == 0x51 and len(payload) == 3:
                        tempo_changes.append((tick, int.from_bytes(payload, "big")))
                    continue
                if first in (0xF0, 0xF7):
                    length, pos = _read_vlq(raw_bytes, pos)
                    pos += length
                    continue
                running_status = first
                if pos >= end:
                    break
                data1 = raw_bytes[pos]
                pos += 1
            else:
                if not running_status:
                    raise ValueError("File MIDI lỗi: gặp dữ liệu thiếu status byte.")
                data1 = first
                pos += 1

            cmd = running_status & 0xF0
            channel = running_status & 0x0F
            if cmd in (0xC0, 0xD0):
                continue
            if pos >= end:
                break
            data2 = raw_bytes[pos]
            pos += 1

            if channel == 9:  # Skip GM percussion channel 10
                continue
            if cmd == 0x90 and data2 > 0:
                active.setdefault((channel, data1), []).append(tick)
            elif cmd == 0x80 or (cmd == 0x90 and data2 == 0):
                stack = active.get((channel, data1))
                if stack:
                    start_t = stack.pop(0)
                    if tick > start_t:
                        finished.setdefault(channel, []).append((start_t, tick, data1))

        for notes in finished.values():
            if notes:
                track_notes.append(notes)
        pos = end

    if not track_notes:
        raise ValueError("Không tìm thấy nốt nhạc nào trong file MIDI (hoặc chỉ có kênh trống).")

    # Build piecewise-linear tick -> seconds tempo map
    tempo_changes.sort(key=lambda x: x[0])
    segments = []  # (start_tick, start_sec, us_per_beat)
    cur_tick = 0
    cur_sec = 0.0
    cur_tempo = 500_000
    for t_tick, t_us in tempo_changes:
        if t_tick > cur_tick:
            cur_sec += ((t_tick - cur_tick) * cur_tempo) / (ticks_per_beat * 1_000_000.0)
            cur_tick = t_tick
        cur_tempo = t_us
        if segments and segments[-1][0] == cur_tick:
            segments[-1] = (cur_tick, cur_sec, cur_tempo)
        else:
            segments.append((cur_tick, cur_sec, cur_tempo))

    def tick_to_sec(target_tick):
        lo, hi = 0, len(segments) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if segments[mid][0] <= target_tick:
                lo = mid
            else:
                hi = mid - 1
        s_tick, s_sec, s_us = segments[lo]
        return s_sec + ((target_tick - s_tick) * s_us) / (ticks_per_beat * 1_000_000.0)

    # Pick the best melody candidate among tracks/channels
    max_len = max(len(n) for n in track_notes)
    best_notes = None
    best_track_score = None
    for notes in track_notes:
        if len(notes) < max(1, int(max_len * 0.15)):
            continue
        starts = {}
        for s_t, _e_t, p in notes:
            starts.setdefault(s_t, []).append(p)
        mono_ratio = sum(1 for v in starts.values() if len(v) == 1) / max(1, len(starts))
        avg_pitch = sum(max(v) for v in starts.values()) / max(1, len(starts))
        pitch_bonus = -abs(avg_pitch - 68.0) * 0.02
        score = (round(mono_ratio, 2) + pitch_bonus, len(starts))
        if best_track_score is None or score > best_track_score:
            best_track_score = score
            best_notes = notes

    # Skyline melody extraction: group near-simultaneous onsets (<= 8ms), keep highest pitch
    timed = sorted((tick_to_sec(s), tick_to_sec(e), p) for s, e, p in best_notes)
    grouped = []
    for s_sec, e_sec, pitch in timed:
        if grouped and abs(s_sec - grouped[-1][0]) <= 0.008:
            prev_s, prev_e, prev_p = grouped[-1]
            if pitch > prev_p or (pitch == prev_p and e_sec > prev_e):
                grouped[-1] = (prev_s, e_sec, pitch)
        else:
            grouped.append((s_sec, e_sec, pitch))

    shift = choose_best_transpose([p for _s, _e, p in grouped])
    events = []
    for idx, (s_sec, e_sec, pitch) in enumerate(grouped):
        if idx + 1 < len(grouped):
            next_start = grouped[idx + 1][0]
            actual_end = min(e_sec, next_start)
            hold = max(0.015, actual_end - s_sec)
            gap = max(0.0, next_start - (s_sec + hold))
        else:
            hold = max(0.015, e_sec - s_sec)
            gap = 0.0
        note_str, modifiers = offset_to_harmonica(pitch + shift - 60)
        events.append([note_str, round(hold, 6), round(gap, 6), modifiers])

    return events, shift


def import_midi_files_to_config(midi_paths, config_path=CONFIG_PATH):
    """Import one or more .mid/.midi files directly into config.json."""
    data = load_config_file(config_path)
    songs = data["songs"]
    imported = []
    for path_str in midi_paths:
        m_path = Path(path_str)
        raw = m_path.read_bytes()
        events, shift = midi_bytes_to_events(raw)
        base_title = m_path.stem.strip() or "MIDI Song"
        title = base_title
        suffix = 2
        while title in songs:
            title = f"{base_title} ({suffix})"
            suffix += 1
        songs[title] = events
        imported.append((title, len(events), shift))

    validate_config(data)
    config_path.write_text(json.dumps(data, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
    return imported


# ---------------------------------------------------------------------------
# Runtime playback engine & global state
# ---------------------------------------------------------------------------
CONFIG = {}
SETTINGS = {}
NOTE_MAP = {}
MOUSE_MAP = {}
SONGS = {}
HOTKEY_LABELS = {}
HOTKEYS = {}
_config_mtime = None

is_playing = False
current_song_index = 0
run_token = 0
state_lock = threading.RLock()
console_lock = threading.Lock()


def apply_config_data(data, mtime=None):
    global CONFIG, SETTINGS, NOTE_MAP, MOUSE_MAP, SONGS, HOTKEY_LABELS, HOTKEYS
    global current_song_index, _config_mtime

    resolved_labels = resolve_hotkeys_dict(data["hotkeys"])
    resolved_tokens = {action: parse_hotkey(val) for action, val in resolved_labels.items()}

    with state_lock:
        old_names = list(SONGS.keys())
        old_selected = old_names[current_song_index] if (old_names and current_song_index < len(old_names)) else None

        CONFIG = data
        SETTINGS = data["settings"]
        NOTE_MAP = {str(k): str(v).lower() for k, v in data["note_map"].items()}
        MOUSE_MAP = {str(k).upper(): str(v).lower() for k, v in data["mouse_map"].items()}
        SONGS = data["songs"]
        HOTKEY_LABELS = resolved_labels
        HOTKEYS = resolved_tokens
        _config_mtime = mtime

        new_names = list(SONGS.keys())
        if old_selected in SONGS:
            current_song_index = new_names.index(old_selected)
        elif new_names:
            current_song_index = min(current_song_index, len(new_names) - 1)
        else:
            current_song_index = 0

        pydirectinput.PAUSE = float(SETTINGS.get("pydirectinput_pause_seconds", 0.001))
        pydirectinput.FAILSAFE = bool(SETTINGS.get("failsafe", False))


def maybe_reload_config(force=False):
    """Hot-reload config.json if modified on disk without crashing on temporary syntax errors."""
    try:
        mtime = CONFIG_PATH.stat().st_mtime if CONFIG_PATH.exists() else None
    except OSError:
        return None
    if not force and mtime is not None and mtime == _config_mtime:
        return None
    try:
        data = load_config_file(CONFIG_PATH)
        mtime = CONFIG_PATH.stat().st_mtime
        apply_config_data(data, mtime=mtime)
        return f"Đã tự nạp lại config.json ({len(SONGS)} bài)."
    except Exception as exc:
        if force:
            raise
        return f"Cảnh báo: config.json mới lưu bị lỗi ({exc}) -> đang giữ cấu hình cũ."


def is_active(token):
    with state_lock:
        return is_playing and token == run_token


def precise_wait(target_time, token, locked_hwnd=0, check_focus=False):
    """Wait until target_time, stopping quickly on hotkey cancel or Alt-Tab focus loss."""
    while True:
        if not is_active(token):
            return False, None
        if check_focus and locked_hwnd:
            fg = get_foreground_hwnd()
            if fg and fg != locked_hwnd:
                return False, "Đã tự dừng nhạc vì chuyển cửa sổ (Alt-Tab) để tránh bấm nhầm chuột/phím."
        remaining = target_time - time.perf_counter()
        if remaining <= 0:
            return True, None
        if remaining > 0.004:
            time.sleep(min(remaining - 0.001, 0.01))
        else:
            time.sleep(min(remaining, 0.001))


def normalize_event(event):
    note, hold, gap, buttons = event
    return str(note), float(hold), float(gap), [str(x).upper() for x in buttons]


def resolve_note_key(note):
    if note.upper() == "REST":
        return None
    key = NOTE_MAP.get(note)
    if key is None and note.lower() in set(NOTE_MAP.values()):
        key = note.lower()
    if key is None:
        raise ValueError(f"Không có mapping cho nốt '{note}' trong note_map.")
    return key


def song_stats(events):
    speed = float(SETTINGS.get("speed_multiplier", 1.0))
    total = 0.0
    count = 0
    for note, hold, gap, _buttons in events:
        total += (float(hold) + float(gap)) / speed
        if str(note).upper() != "REST":
            count += 1
    return count, total


def sync_mouse_modifiers(desired_modifiers, held_buttons):
    """Press newly needed mouse buttons and release ones no longer needed."""
    desired_actual = []
    for mod in desired_modifiers:
        actual = MOUSE_MAP.get(mod.upper())
        if actual is None:
            raise ValueError(f"Không có mouse_map cho '{mod}'.")
        if actual not in desired_actual:
            desired_actual.append(actual)

    for btn in list(reversed(held_buttons)):
        if btn not in desired_actual:
            try:
                pydirectinput.mouseUp(button=btn)
            finally:
                held_buttons.remove(btn)

    for btn in desired_actual:
        if btn not in held_buttons:
            pydirectinput.mouseDown(button=btn)
            held_buttons.append(btn)


def release_all_inputs(held_key, held_buttons):
    if held_key is not None:
        try:
            pydirectinput.keyUp(held_key)
        except Exception:
            pass
    for btn in list(reversed(held_buttons)):
        try:
            pydirectinput.mouseUp(button=btn)
        except Exception:
            pass
        finally:
            held_buttons.remove(btn)


def show_status(message=None):
    with state_lock:
        clear = bool(SETTINGS.get("clear_console", True))
        song_names = list(SONGS.keys())
        idx = current_song_index
        song_name = song_names[idx] if (song_names and idx < len(song_names)) else "(không có bài)"
        total_songs = len(song_names)
        playing = is_playing
        credit = CONFIG.get("credit", CREDIT)
        note_line = "  ".join(f"{n}={k}" for n, k in NOTE_MAP.items())
        hk = dict(HOTKEY_LABELS)
        speed = float(SETTINGS.get("speed_multiplier", 1.0))
        focus_guard = bool(SETTINGS.get("stop_on_focus_change", True))

    admin_ok = is_user_admin()
    with console_lock:
        if clear:
            os.system("cls" if os.name == "nt" else "clear")
        print("=" * 70)
        print(f"  {APP_NAME} v{APP_VERSION} | Credit: {credit}")
        print("=" * 70)
        print(f"Bài hiện tại [{idx + 1}/{total_songs}]: {song_name}")
        print("Phím kèn: " + note_line)
        print("Modifier chuột: LEFT (-1 oct) / MIDDLE (+1 semi) / RIGHT (+1 oct)")
        print("-" * 70)
        if "prev_song" in hk:
            print(f"{hk['prev_song']:<6} : Bài trước")
        print(f"{hk.get('next_song', 'F7'):<6} : Bài kế tiếp")
        print(f"{hk.get('play_pause', 'F8'):<6} : Bắt đầu / dừng bài (tự nạp lại config.json nếu có sửa)")
        print(f"{hk.get('exit', 'F9'):<6} : Thoát")
        guard_label = "BẬT (Alt-Tab tự dừng)" if focus_guard else "TẮT"
        print(f"Tốc độ: {speed:.2f}x | Bảo vệ Alt-Tab: {guard_label}")
        if not admin_ok:
            print("CẢNH BÁO: Chưa chạy quyền Administrator — trong game có thể không nhận phím!")
        print("-" * 70)
        print("Trạng thái: " + ("ĐANG PHÁT" if playing else "DỪNG"))
        if message:
            print(message)
        print("=" * 70)


def play_music(token, song_name, events):
    speed = float(SETTINGS.get("speed_multiplier", 1.0))
    startup_delay = float(SETTINGS.get("startup_delay_seconds", 1.0))
    focus_guard = bool(SETTINGS.get("stop_on_focus_change", True))
    window_keyword = str(SETTINGS.get("game_window_keyword", "")).strip()

    normalized = [normalize_event(event) for event in events]
    resolved_keys = [resolve_note_key(n) for n, _h, _g, _b in normalized]
    note_count, total_time = song_stats(normalized)
    show_status(f"Đang chuẩn bị phát ({startup_delay:.1f}s): {song_name} | {note_count} nốt | ~{total_time:.1f}s")

    note_start = time.perf_counter() + startup_delay
    ok, stop_reason = precise_wait(note_start, token)
    if not ok:
        return

    fg_hwnd = get_foreground_hwnd()
    console_hwnd = get_console_hwnd()
    if fg_hwnd and console_hwnd and fg_hwnd == console_hwnd:
        with state_lock:
            if token == run_token:
                global is_playing
                is_playing = False
        show_status("Đã hủy phát: Hãy click vào cửa sổ Delta Force trước khi hết thời gian chờ!")
        return

    if window_keyword and fg_hwnd:
        title = get_window_title(fg_hwnd)
        if window_keyword.lower() not in title.lower():
            with state_lock:
                if token == run_token:
                    is_playing = False
            show_status(f"Đã hủy phát: Cửa sổ hiện tại ('{title}') không khớp '{window_keyword}'.")
            return

    locked_hwnd = fg_hwnd if focus_guard else 0
    show_status(f"Đang phát: {song_name} | {note_count} nốt | {len(events)} event | ~{total_time:.1f}s")
    # Reset clock right after console print so cls latency does not eat the first note.
    note_start = time.perf_counter()

    held_buttons = []
    held_key = None
    error_msg = None

    try:
        total_events = len(normalized)
        for idx, (note, hold, gap, buttons) in enumerate(normalized):
            ok, stop_reason = precise_wait(note_start, token, locked_hwnd=locked_hwnd, check_focus=focus_guard)
            if not ok:
                break

            # Resync if OS stalled heavily (>250ms) so notes don't burst all at once.
            now = time.perf_counter()
            if now - note_start > 0.25:
                note_start = now

            hold_sec = hold / speed
            gap_sec = gap / speed
            next_event_start = note_start + hold_sec + gap_sec
            key = resolved_keys[idx]

            if key is None:  # REST
                sync_mouse_modifiers([], held_buttons)
                ok, stop_reason = precise_wait(
                    note_start + hold_sec, token, locked_hwnd=locked_hwnd, check_focus=focus_guard
                )
                if not ok:
                    break
            else:
                next_key = resolved_keys[idx + 1] if (idx + 1 < total_events) else None
                retrigger_gap = 0.0
                if next_key == key and gap_sec < _RETRIGGER_GAP_SECONDS:
                    retrigger_gap = min(_RETRIGGER_GAP_SECONDS - gap_sec, hold_sec * 0.3)

                sync_mouse_modifiers(buttons, held_buttons)
                pydirectinput.keyDown(key)
                held_key = key

                key_up_time = max(time.perf_counter() + 0.002, note_start + hold_sec - retrigger_gap)
                ok, stop_reason = precise_wait(
                    key_up_time, token, locked_hwnd=locked_hwnd, check_focus=focus_guard
                )
                pydirectinput.keyUp(key)
                held_key = None
                if not ok:
                    break

            note_start = next_event_start
    except Exception as exc:
        error_msg = f"Lỗi khi phát bài '{song_name}': {exc}"
    finally:
        release_all_inputs(held_key, held_buttons)
        should_refresh = False
        with state_lock:
            if token == run_token:
                is_playing = False
                should_refresh = True
        if error_msg:
            show_status(error_msg)
        elif should_refresh:
            show_status(stop_reason or f"Đã phát xong: {song_name}")


def toggle_play():
    global is_playing, run_token
    reload_note = None
    with state_lock:
        currently_playing = is_playing
    if not currently_playing:
        reload_note = maybe_reload_config(force=False)

    with state_lock:
        if is_playing:
            is_playing = False
            run_token += 1
            message = "Đã dừng bài. Nhấn phím phát để chạy lại từ đầu."
            should_start = False
        else:
            if not SONGS:
                show_status("config.json không có bài hát.")
                return
            is_playing = True
            run_token += 1
            token = run_token
            song_names = list(SONGS.keys())
            song_name = song_names[current_song_index]
            events = SONGS[song_name]
            message = reload_note or "Đang chuẩn bị phát..."
            should_start = True

    if not should_start:
        show_status(message)
    else:
        if reload_note:
            show_status(reload_note)
        threading.Thread(target=play_music, args=(token, song_name, events), daemon=True).start()


def switch_song(step=1):
    global current_song_index, is_playing, run_token
    reload_note = maybe_reload_config(force=False)
    with state_lock:
        is_playing = False
        run_token += 1
        song_names = list(SONGS.keys())
        if song_names:
            current_song_index = (current_song_index + step) % len(song_names)
    direction = "bài kế tiếp" if step >= 0 else "bài trước"
    msg = f"Đã chuyển sang {direction}."
    if reload_note:
        msg = f"{msg} ({reload_note})"
    show_status(msg)


def key_matches(pressed, expected):
    if expected is None:
        return False
    if isinstance(expected, str):
        try:
            return getattr(pressed, "char", None) is not None and pressed.char.lower() == expected.lower()
        except Exception:
            return False
    return pressed == expected


def on_press(key):
    global is_playing, run_token
    with state_lock:
        hk = dict(HOTKEYS)
        credit = CONFIG.get("credit", CREDIT)

    if key_matches(key, hk.get("play_pause")):
        toggle_play()
    elif key_matches(key, hk.get("next_song")):
        switch_song(1)
    elif "prev_song" in hk and key_matches(key, hk.get("prev_song")):
        switch_song(-1)
    elif key_matches(key, hk.get("exit")):
        with state_lock:
            is_playing = False
            run_token += 1
        with console_lock:
            print("\nĐã thoát chương trình. Credit: " + str(credit))
        return False


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    midi_args = [a for a in args if Path(a).suffix.lower() in (".mid", ".midi")]

    if midi_args:
        try:
            imported = import_midi_files_to_config(midi_args, CONFIG_PATH)
            print("=" * 70)
            print(f"  {APP_NAME} v{APP_VERSION} - Nhập MIDI thành công!")
            print("=" * 70)
            for title, count, shift in imported:
                sign = f"+{shift}" if shift >= 0 else str(shift)
                print(f"  + '{title}': {count} nốt (dịch tông tự động: {sign} semitone)")
            print(f"\nĐã lưu vào: {CONFIG_PATH}")
            print("Mở lại chương trình bình thường để phát bài nhạc mới trong game.")
            pause_before_exit()
            return
        except Exception as exc:
            print("LỖI NHẬP MIDI:", exc)
            pause_before_exit()
            raise SystemExit(1)

    try:
        maybe_reload_config(force=True)
    except Exception as exc:
        print("LỖI CONFIG:", exc)
        print("Đặt config.json hợp lệ cùng thư mục với file .py/.exe rồi thử lại.")
        pause_before_exit()
        raise SystemExit(1)

    show_status("Đưa Delta Force về cửa sổ nhận input kèn trước khi phát.")
    with Listener(on_press=on_press) as listener:
        listener.join()


if __name__ == "__main__":
    main()
