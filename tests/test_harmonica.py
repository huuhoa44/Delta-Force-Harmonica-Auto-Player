# -*- coding: utf-8 -*-
import base64
import copy
import json
import struct
import sys
import tempfile
import types
import unittest
import zlib
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _install_fake_input_modules():
    """Provide lightweight stubs if pydirectinput/pynput are not installed in test env."""
    if "pydirectinput" not in sys.modules:
        pdi = types.ModuleType("pydirectinput")
        pdi.PAUSE = 0.001
        pdi.FAILSAFE = False
        pdi.calls = []
        pdi.keyDown = lambda k: pdi.calls.append(("keyDown", k))
        pdi.keyUp = lambda k: pdi.calls.append(("keyUp", k))
        pdi.mouseDown = lambda button="left": pdi.calls.append(("mouseDown", button))
        pdi.mouseUp = lambda button="left": pdi.calls.append(("mouseUp", button))
        sys.modules["pydirectinput"] = pdi

    if "pynput" not in sys.modules:
        pynput_mod = types.ModuleType("pynput")
        kb_mod = types.ModuleType("pynput.keyboard")

        class FakeKey:
            esc = "Key.esc"
            space = "Key.space"
            enter = "Key.enter"
            tab = "Key.tab"
            for _i in range(1, 13):
                locals()[f"f{_i}"] = f"Key.f{_i}"

        class FakeListener:
            def __init__(self, on_press=None):
                self.on_press = on_press

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def join(self):
                pass

        kb_mod.Key = FakeKey
        kb_mod.Listener = FakeListener
        pynput_mod.keyboard = kb_mod
        sys.modules["pynput"] = pynput_mod
        sys.modules["pynput.keyboard"] = kb_mod


_install_fake_input_modules()
import DeltaForceHarmonica as app  # noqa: E402


def _vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(out))


def _build_test_midi():
    """Create a Format-1 SMF with a tempo change (120 -> 240 BPM), running status & drums."""
    tpb = 480
    # Track 0: tempo 120 BPM (500000 us) at tick 0, then 240 BPM (250000 us) at tick 960
    t0_body = (
        b"\x00\xff\x51\x03" + (500_000).to_bytes(3, "big")
        + _vlq(960) + b"\xff\x51\x03" + (250_000).to_bytes(3, "big")
        + b"\x00\xff\x2f\x00"
    )
    # Track 1: melody on channel 0 using running status + drum noise on channel 9
    t1_events = bytearray()
    # Drum hit at tick 0..10 (channel 9)
    t1_events += _vlq(0) + bytes([0x99, 36, 100])
    t1_events += _vlq(10) + bytes([0x99, 36, 0])
    # Melody Note 1 at tick 10..490 (480 ticks @ 120 BPM = 0.5s): C4 (60)
    t1_events += _vlq(0) + bytes([0x90, 60, 100])
    t1_events += _vlq(480) + bytes([60, 0])  # Running status 0x90 vel 0!
    # Melody Note 2 at tick 490..960 (470 ticks @ 120 BPM): C#4 (61)
    t1_events += _vlq(0) + bytes([61, 100])  # Running status 0x90!
    t1_events += _vlq(470) + bytes([61, 0])
    # At tick 960 tempo becomes 240 BPM (250_000 us/beat -> 480 ticks = 0.25s)
    # Melody Note 3 at tick 960..1440: C5 (72)
    t1_events += _vlq(0) + bytes([72, 100])
    t1_events += _vlq(480) + bytes([0x80, 72, 64])
    # Gap of 240 ticks (0.125s @ 240 BPM), then Note 4 at 1680..2160: D5 (74)
    t1_events += _vlq(240) + bytes([0x90, 74, 100])
    t1_events += _vlq(480) + bytes([0x80, 74, 0])
    # Note 5 at 2160..2640: C3 (48)
    t1_events += _vlq(0) + bytes([0x90, 48, 100])
    t1_events += _vlq(480) + bytes([0x80, 48, 0])
    t1_events += b"\x00\xff\x2f\x00"

    header = b"MThd" + struct.pack(">IHHH", 6, 1, 2, tpb)
    trk0 = b"MTrk" + struct.pack(">I", len(t0_body)) + t0_body
    trk1 = b"MTrk" + struct.pack(">I", len(t1_events)) + bytes(t1_events)
    return header + trk0 + trk1


class HarmonicaTests(unittest.TestCase):
    def setUp(self):
        self.repo_cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))

    def test_embedded_default_config_matches_repo_config(self):
        self.assertTrue(app.RELEASE_URL.endswith("/releases"))
        app.configure_utf8_console()
        embedded_raw = zlib.decompress(base64.b64decode(app._DEFAULT_CONFIG_B64)).decode("utf-8")
        embedded_json = json.loads(embedded_raw)
        self.assertEqual(embedded_json, self.repo_cfg)
        app.validate_config(self.repo_cfg)

    def test_validate_config_catches_invalid_note_and_rest_buttons(self):
        bad_note = copy.deepcopy(self.repo_cfg)
        bad_note["songs"]["Test"] = [["9", 0.2, 0.0, []]]
        with self.assertRaisesRegex(ValueError, "nốt '9' không có trong note_map"):
            app.validate_config(bad_note)

        bad_rest = copy.deepcopy(self.repo_cfg)
        bad_rest["songs"]["Test"] = [["REST", 0.2, 0.0, ["MIDDLE"]]]
        with self.assertRaisesRegex(ValueError, "REST không được kèm chuột"):
            app.validate_config(bad_rest)

    def test_backward_compatible_hotkeys_without_prev_song(self):
        legacy = copy.deepcopy(self.repo_cfg)
        legacy["hotkeys"] = {"play_pause": "F8", "next_song": "F7", "exit": "F9"}
        app.validate_config(legacy)
        resolved = app.resolve_hotkeys_dict(legacy["hotkeys"])
        self.assertEqual(resolved["prev_song"], "F6")

        # If F6 is already taken by play_pause in a legacy config, prev_song is gracefully omitted
        legacy_f6 = copy.deepcopy(self.repo_cfg)
        legacy_f6["hotkeys"] = {"play_pause": "F6", "next_song": "F7", "exit": "F9"}
        resolved_f6 = app.resolve_hotkeys_dict(legacy_f6["hotkeys"])
        self.assertNotIn("prev_song", resolved_f6)

    def test_stateful_mouse_modifiers_and_clean_release(self):
        cfg = copy.deepcopy(self.repo_cfg)
        cfg["settings"]["startup_delay_seconds"] = 0.0
        cfg["settings"]["clear_console"] = False
        cfg["settings"]["stop_on_focus_change"] = False
        app.apply_config_data(cfg)

        calls = []
        with (
            mock.patch.object(app.pydirectinput, "keyDown", side_effect=lambda k: calls.append(("kd", k))),
            mock.patch.object(app.pydirectinput, "keyUp", side_effect=lambda k: calls.append(("ku", k))),
            mock.patch.object(app.pydirectinput, "mouseDown", side_effect=lambda button: calls.append(("md", button))),
            mock.patch.object(app.pydirectinput, "mouseUp", side_effect=lambda button: calls.append(("mu", button))),
            mock.patch.object(app, "get_foreground_hwnd", return_value=100),
            mock.patch.object(app, "get_console_hwnd", return_value=200),
            mock.patch.object(app, "show_status"),
        ):
            events = [
                ["2", 0.01, 0.0, ["MIDDLE"]],
                ["2", 0.01, 0.0, ["MIDDLE"]],
                ["4", 0.01, 0.0, ["LEFT", "MIDDLE"]],
                ["REST", 0.005, 0.0, []],
            ]
            with app.state_lock:
                app.is_playing = True
                app.run_token = 42
            app.play_music(42, "UnitTestSong", events)

        # Middle mouse pressed ONCE across first 3 notes, left added on 3rd, both released on REST!
        mouse_downs = [c for c in calls if c[0] == "md"]
        mouse_ups = [c for c in calls if c[0] == "mu"]
        self.assertEqual(mouse_downs, [("md", "middle"), ("md", "left")])
        self.assertCountEqual(mouse_ups, [("mu", "left"), ("mu", "middle")])
        key_downs = [c for c in calls if c[0] == "kd"]
        key_ups = [c for c in calls if c[0] == "ku"]
        self.assertEqual(key_downs, [("kd", "x"), ("kd", "x"), ("kd", "v")])
        self.assertEqual(key_ups, [("ku", "x"), ("ku", "x"), ("ku", "v")])
        self.assertFalse(app.is_playing)

    def test_alt_tab_focus_loss_stops_and_releases_immediately(self):
        cfg = copy.deepcopy(self.repo_cfg)
        cfg["settings"]["startup_delay_seconds"] = 0.0
        cfg["settings"]["clear_console"] = False
        cfg["settings"]["stop_on_focus_change"] = True
        app.apply_config_data(cfg)

        calls = []
        # First check sees window 100 (game), then changes to 999 (Discord/Alt-Tab)
        fg_sequence = iter([100, 100, 999, 999, 999])
        statuses = []
        with (
            mock.patch.object(app.pydirectinput, "keyDown", side_effect=lambda k: calls.append(("kd", k))),
            mock.patch.object(app.pydirectinput, "keyUp", side_effect=lambda k: calls.append(("ku", k))),
            mock.patch.object(app.pydirectinput, "mouseDown", side_effect=lambda button: calls.append(("md", button))),
            mock.patch.object(app.pydirectinput, "mouseUp", side_effect=lambda button: calls.append(("mu", button))),
            mock.patch.object(app, "get_foreground_hwnd", side_effect=lambda: next(fg_sequence, 999)),
            mock.patch.object(app, "get_console_hwnd", return_value=200),
            mock.patch.object(app, "show_status", side_effect=lambda m=None: statuses.append(m)),
        ):
            events = [
                ["1", 0.5, 0.0, ["LEFT"]],
                ["2", 0.5, 0.0, []],
            ]
            with app.state_lock:
                app.is_playing = True
                app.run_token = 77
            app.play_music(77, "AltTabTest", events)

        # Second note must NOT play, and first note's key + left mouse must be released!
        self.assertEqual([c for c in calls if c[0] == "kd"], [("kd", "z")])
        self.assertEqual([c for c in calls if c[0] == "ku"], [("ku", "z")])
        self.assertEqual([c for c in calls if c[0] == "mu"], [("mu", "left")])
        self.assertTrue(any(s and "Alt-Tab" in s for s in statuses))

    def test_midi_parser_and_config_import(self):
        midi_bytes = _build_test_midi()
        events, shift = app.midi_bytes_to_events(midi_bytes)
        self.assertEqual(shift, 0)
        self.assertEqual(len(events), 5)

        # Verify pitch mapping & tempo-change timing (120 BPM -> 240 BPM)
        self.assertEqual((events[0][0], events[0][3]), ("1", []))
        self.assertAlmostEqual(events[0][1], 0.5, places=3)

        self.assertEqual((events[1][0], events[1][3]), ("1", ["MIDDLE"]))
        self.assertAlmostEqual(events[1][1], 470 / 480 * 0.5, places=3)

        self.assertEqual((events[2][0], events[2][3]), ("8", []))
        self.assertAlmostEqual(events[2][1], 0.25, places=3)
        self.assertAlmostEqual(events[2][2], 0.125, places=3)

        self.assertEqual((events[3][0], events[3][3]), ("2", ["RIGHT"]))
        self.assertAlmostEqual(events[3][1], 0.25, places=3)

        self.assertEqual((events[4][0], events[4][3]), ("1", ["LEFT"]))
        self.assertAlmostEqual(events[4][1], 0.25, places=3)

        # Test importing twice into a temporary config.json checks deduplication & schema validation
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            cfg_path = tmp_dir / "config.json"
            mid_path = tmp_dir / "Demo Melody.mid"
            mid_path.write_bytes(midi_bytes)

            res1 = app.import_midi_files_to_config([str(mid_path)], config_path=cfg_path)
            res2 = app.import_midi_files_to_config([str(mid_path)], config_path=cfg_path)
            self.assertEqual(res1[0][0], "Demo Melody")
            self.assertEqual(res2[0][0], "Demo Melody (2)")

            loaded = app.load_config_file(cfg_path)
            self.assertIn("Demo Melody", loaded["songs"])
            self.assertIn("Demo Melody (2)", loaded["songs"])


if __name__ == "__main__":
    unittest.main()
