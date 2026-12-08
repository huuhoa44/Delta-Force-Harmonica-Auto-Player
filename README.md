<div align="center">

# 🎵 Delta Force Harmonica Auto Player

**Zero-drift MIDI harmonica macro for *Delta Force* — smooth mouse-modifier holding, ~10 ms `Alt+Tab` safety cutoff, live `config.json` hot-reload, and 1-second `.mid` drag-and-drop import.**

[![Latest Release](https://img.shields.io/github/v/release/huuhoa44/Delta-Force-Harmonica-Auto-Player?style=for-the-badge&label=Latest%20Release&color=2ea44f&cacheSeconds=60)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)
[![Download ZIP](https://img.shields.io/badge/Download-Windows%20ZIP%20%2F%20EXE-0078D6?style=for-the-badge&logo=windows)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](DeltaForceHarmonica.py)
[![Author](https://img.shields.io/badge/Credit-huuhoa43-F97316?style=for-the-badge)](https://github.com/huuhoa44)

[**🇬🇧 English Documentation**](#english) • [**🇻🇳 Tài liệu Tiếng Việt**](#tiếng-việt) • [**📦 Download v1.1.0 (Releases)**](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest) • [**🎼 Add `.mid` Songs**](#en-adding-songs)

</div>

---

<a id="english"></a>
# 🇬🇧 English Documentation

## ✨ Key Highlights

- **Zero-Drift MIDI Scheduler:** Locks every note to an absolute performance clock instead of accumulating `SendInput` overhead — rest `gap`s stay intact even on 500+ note arrangements, with automatic `14 ms` retrigger articulation so repeated notes never merge at 60 FPS.
- **Continuous Mouse-Modifier Holding:** Holds shared `LEFT` (-1 octave), `MIDDLE` (+1 semitone), and `RIGHT` (+1 octave) modifiers smoothly across consecutive notes instead of clicking on every single note.
- **`Alt+Tab` Safety Guard (~10 ms):** Automatically stops playback and releases all keyboard/mouse inputs within ~10 ms if window focus leaves *Delta Force*, preventing accidental weapon fire or typing into Discord/browsers.
- **1-Second `.mid` / `.midi` Drag & Drop:** Drop any Standard MIDI File directly onto `DeltaForceHarmonica.exe` — the built-in pure-Python parser reads variable tempo maps, extracts the skyline melody, auto-transposes into the 3-octave harmonica range, and writes the song straight to `config.json`.
- **Live Hot-Reload & UTF-8 Console:** Edit `config.json` and press **F8** (or **F6 / F7**) to reload immediately without restarting or re-approving UAC. Forces UTF-8 (`CP65001`) so Vietnamese/CJK song titles display cleanly on any Windows setup.

---

## 📦 Quick Download — [Releases] (No Python Required)

> [!TIP]
> **Direct Download:** Grab the pre-built Windows package from **[GitHub Releases (Latest — v1.1.0)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)**. You do **not** need Python or VS Code to run the EXE.

1. Go to **[Releases](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)** (also linked on the right sidebar of this GitHub repository).
2. Under **Assets**, download **`DeltaForceHarmonica-v1.1.0-Windows.zip`**.
3. **Extract** the entire folder to your PC (e.g., `Desktop\DeltaForceHarmonica`).
4. Double-click **`DeltaForceHarmonica.exe`** — it is built with `--uac-admin`, so Windows will automatically prompt for **Administrator** access (required so inputs reach *Delta Force*).
5. Open *Delta Force*, enter the in-game **Harmonica** input mode, keep focus on the game window, and press **F8** to play!

> [!IMPORTANT]
> Always keep `DeltaForceHarmonica.exe` and `config.json` side by side in the same extracted folder. Do **not** launch the EXE directly from inside a ZIP preview window.

<details>
<summary><b>🐍 Prefer running from Python source? (Click to expand)</b></summary>

```bash
python -m pip install -r requirements.txt
python DeltaForceHarmonica.py
```
*(Run your terminal as **Administrator** so *Delta Force* accepts simulated keystrokes).*
</details>

---

## 🗂️ Repository File Guide

| File / Directory | Target User | Specific Purpose |
| :--- | :--- | :--- |
| **[Releases (.zip / .exe)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)** | **Players** | Ready-to-run Windows package (`DeltaForceHarmonica.exe` + `config.json`) — extract and play immediately. |
| `config.json` | **Players** | Stores your song playlist, `F6`–`F9` hotkeys, playback speed, safety flags, and note/mouse mappings. |
| `PROMPT_AI_THEM_BAI_HAT.txt` | **Players** | Bilingual (EN/VI) AI prompt containing the exact 38-semitone pitch table to convert sheet music/audio into JSON. |
| `DeltaForceHarmonica.py` | **Developers** | Complete single-file Python source: zero-drift scheduler, Alt-Tab focus lock, and stdlib `.mid` importer. |
| `requirements.txt` | **Python Users** | Declares `pydirectinput` and `pynput` runtime packages when running from `.py` source. |
| `build_exe.bat` | **Maintainers** | One-click PyInstaller build script producing the UAC-Admin `.exe` and release `.zip` bundle. |
| `tests/test_harmonica.py` | **Developers** | Automated 6-test suite verifying MIDI tempo changes, focus-loss release, hotkeys, and JSON validation. |
| `.github/workflows/release.yml` | **CI / CD** | GitHub Actions workflow that runs tests, compiles the Windows `.exe`, and publishes tagged **Releases**. |

---

## 🎮 In-Game Controls & Safety Features

| Default Hotkey | Action | Behavior Details |
| :---: | :--- | :--- |
| **F6** | **Previous Song** | Cycles backward through the `songs` list in `config.json` (stops current playback if active). |
| **F7** | **Next Song** | Cycles forward through the `songs` list in `config.json` (stops current playback if active). |
| **F8** | **Play / Stop** | Starts playback after `startup_delay_seconds` (auto-reloads `config.json` if modified!). Stopping resets to the start. |
| **F9** | **Exit Program** | Immediately halts playback, releases any held keys/mouse buttons, and closes the bot. |

### Built-in Safety Protections
- **`Alt+Tab` Focus-Loss Cutoff (`stop_on_focus_change: true`):** Locks onto the target window handle when playback starts. If you `Alt+Tab` to Discord, a browser, or the desktop mid-song, playback aborts and releases all mouse/keyboard buttons within **~10 ms**.
- **Self-Console Guard:** If the bot's own console window is still focused when `startup_delay_seconds` finishes, playback cancels cleanly instead of typing keys into the terminal.
- **Included Starter Songs:**
  1. `Chuot Xin An` *(49 events — simple natural-note melody, great for quick testing)*
  2. `TAKEDISKRUSH - Full Sheet (Slowed)` *(572 events — full multi-octave arrangement using `LEFT` + `MIDDLE` modifiers)*
  3. `BÀI CA ĐAU KHỔ CỦA KẺ CÔ ĐƠN (寂寞的人伤心的歌)` *(266 events — expressive low/mid/high octave piece)*

---

## 🎹 Harmonica Key & 38-Semitone Pitch Map

*Delta Force* maps 8 diatonic scale degrees (`1`–`8`) to the bottom keyboard row (`z`–`,`), while mouse buttons shift octaves and accidentals — giving **more than 3 full chromatic octaves** (`-12` to `+25` semitones relative to Middle C):

| Note ID | Default Key | Base Pitch (Mid Octave) | Semitone Offset | Mouse Modifier | Pitch Shift Effect |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `"1"` | `z` | C4 | `0` | *(none)* `[]` | Natural middle octave (`0` .. `+12`) |
| `"2"` | `x` | D4 | `+2` | `["MIDDLE"]` | **+1 semitone** (sharp / accidental, e.g. `"1"+MIDDLE` = C#) |
| `"3"` | `c` | E4 | `+4` | `["LEFT"]` | **-1 octave** (`-12` semitones, low octave C3..B3) |
| `"4"` | `v` | F4 | `+5` | `["RIGHT"]` | **+1 octave** (`+12` semitones, high octave C5..C6) |
| `"5"` | `b` | G4 | `+7` | `["LEFT", "MIDDLE"]` | **-1 octave + 1 semitone** (`-11` semitones, e.g. C#3) |
| `"6"` | `n` | A4 | `+9` | `["RIGHT", "MIDDLE"]` | **+1 octave + 1 semitone** (`+13` semitones) |
| `"7"` | `m` | B4 | `+11` | — | *(Tip: use `"8"` `[]` for `+12` and `"8"` `["MIDDLE"]` for `+13`)* |
| `"8"` | `,` | C5 | `+12` | `"REST"` + `[]` | Silent musical rest (must have empty `[]` mouse list) |

---

<a id="en-adding-songs"></a>
## 🎼 Adding New Songs (2 Ways)

### Method 1 — Drag & Drop a `.mid` / `.midi` File (Fastest — 1 Second!)
1. Download any `.mid` or `.midi` file of your favorite song.
2. **Drag and drop the `.mid` file directly onto `DeltaForceHarmonica.exe`** (or run `python DeltaForceHarmonica.py your_song.mid`).
3. The built-in converter automatically:
   - Reads the exact MIDI `ticks_per_beat` and all `Set Tempo` changes across the track.
   - Filters out percussion (MIDI Channel 10) and extracts the primary skyline melody line.
   - Auto-transposes by octaves (`±12` semitones) to fit `[-12, +25]` while keeping the original key.
   - Appends the validated song straight into `config.json` (auto-numbering duplicates like `Song (2)`).

### Method 2 — AI Conversion Prompt or Manual JSON Editing
1. Open `PROMPT_AI_THEM_BAI_HAT.txt`, copy the **`[EN]`** section at the top, and send it to ChatGPT / Gemini / Claude along with sheet music, numbered notation, MIDI, or clear audio.
2. Open `config.json` in Notepad or VS Code (do **not** use Microsoft Word).
3. Paste the returned song snippet inside the `"songs": { ... }` object (remember to add a comma `,` after the previous song's closing `]`), and save as **UTF-8**.
4. Press **F8** (or **F6 / F7**) — the bot hot-reloads your updated `config.json` on the fly!

**Event Schema Example:**
```json
"Sample Melody": [
    ["5", 0.25, 0.0, []],
    ["6", 0.25, 0.0, ["MIDDLE"]],
    ["2", 0.50, 0.0, ["RIGHT"]],
    ["REST", 0.50, 0.0, []]
]
```
- **Element 1 (`note`):** String `"1"`–`"8"` from `note_map`, or `"REST"` for silence.
- **Element 2 (`hold`):** How long (in seconds, `>= 0`) to hold the note down.
- **Element 3 (`gap`):** Extra pause (in seconds, `>= 0`) after releasing the note before the next event.
- **Element 4 (`mouse_buttons`):** Array of modifiers (`[]`, `["LEFT"]`, `["MIDDLE"]`, `["RIGHT"]`, `["LEFT", "MIDDLE"]`, etc.). `"REST"` must always use `[]`.

> [!WARNING]
> Standard JSON does **not** allow `#` or `//` comments or trailing commas. Keep required top-level keys (`schema_version`, `settings`, `hotkeys`, `note_map`, `mouse_map`, `songs`) intact.

---

## ⚙️ Configuration Reference (`config.json`)

| Field | Default | Description |
| :--- | :---: | :--- |
| `settings.speed_multiplier` | `1.0` | Playback tempo ratio (`1.10` = 10% faster, `0.85` = 15% slower; valid range `(0, 10]`). |
| `settings.startup_delay_seconds` | `1.0` | Countdown (seconds, `0..30`) after pressing **F8** before the first note plays. |
| `settings.stop_on_focus_change` | `true` | Immediately stop and release inputs if the active foreground window changes (`Alt+Tab`). |
| `settings.game_window_keyword` | `""` *(optional)* | If set (e.g. `"Delta Force"`), restricts playback strictly to windows matching that title. |
| `settings.pydirectinput_pause_seconds` | `0.001` | Small internal delay per `pydirectinput` call (`0..1` seconds). |
| `settings.failsafe` | `false` | Enable/disable `pydirectinput` screen-corner emergency abort. |
| `settings.clear_console` | `true` | Clear the terminal before redrawing the status dashboard. |
| `hotkeys.prev_song` | `"F6"` | Optional hotkey for previous song (`""` or omit if unused; defaults to `F6` when free). |
| `hotkeys.next_song` | `"F7"` | Hotkey to skip to the next song (`F1`–`F12`, `ESC`, `SPACE`, `ENTER`, `TAB`, or 1 char). |
| `hotkeys.play_pause` | `"F8"` | Hotkey to start/stop playback and trigger live `config.json` hot-reload. |
| `hotkeys.exit` | `"F9"` | Hotkey to release inputs and quit the application. *(All active hotkeys must be unique).* |

---

## 🛠️ Troubleshooting

- **Bot runs, but no keys register inside *Delta Force*:**
  1. Ensure the bot is running as **Administrator** (check the console dashboard — a warning appears if Admin rights are missing).
  2. Confirm you are inside the in-game Harmonica UI and clicked into the *Delta Force* window before `startup_delay_seconds` finished.
  3. Verify your in-game keybinds match `note_map` (`z x c v b n m ,`) and `mouse_map`.
- **`config.json` syntax / validation error:**
  - The console window stays open and prints the exact **line/column** (for JSON syntax typos) or **song name + event index** (for invalid notes/modifiers). Fix the typo, or delete `config.json` and relaunch to auto-restore the built-in default configuration.
- **Repeated fast notes merge together on low FPS:**
  - Lower `settings.speed_multiplier` slightly (e.g. `0.95`) or ensure the game runs at stable frame rates (`>= 45 FPS`).
- **Windows SmartScreen warning when opening the EXE:**
  - Unsigned PyInstaller executables commonly trigger SmartScreen on first launch (*More info → Run anyway* only if downloaded from this repository's official **[Releases](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases)**; alternatively inspect and run `DeltaForceHarmonica.py` directly with Python). Never disable Windows Defender arbitrarily.

---

## 📋 Release Changelog

### `v1.1.0` *(Latest)*
- **Timing & Audio:** Fixed cumulative `SendInput` timing drift that swallowed rest `gap`s on long songs; added stateful mouse-modifier holding across consecutive notes and `14 ms` repeated-key retrigger articulation.
- **Safety & UX:** Added ~10 ms `Alt+Tab` focus-loss auto-stop (`stop_on_focus_change`), self-console typing protection, Administrator privilege check, persistent error prompt on `.exe` startup failures, live `config.json` hot-reload, UTF-8 console codepage setup (`CP65001`), and **F6** previous-song hotkey.
- **MIDI & Packaging:** Added zero-dependency `.mid`/`.midi` drag-and-drop importer, bilingual AI prompt with full 38-semitone table, 6 automated unit tests, and automated UAC-Admin `.exe`/`.zip` **GitHub Releases**.

### `v1.0.0`
- Initial fan-made release with `config.json` playlist playback and `F7` / `F8` / `F9` controls.

---
---

<a id="tiếng-việt"></a>
# 🇻🇳 Tài liệu Tiếng Việt

## ✨ Tính năng nổi bật

- **Chuẩn nhịp MIDI không trôi thời gian:** Khóa từng nốt nhạc theo đồng hồ thời gian thực tuyệt đối thay vì cộng dồn độ trễ `SendInput` — giữ nguyên 100% khoảng nghỉ `gap` dù bài dài trên 500 nốt, kèm khoảng nhả phím tự động `14 ms` giúp các nốt lặp cùng phím không bị gộp làm một ở 60 FPS.
- **Giữ nút chuột liền mạch:** Giữ nguyên `LEFT` (-1 quãng tám), `MIDDLE` (+1 bán âm), `RIGHT` (+1 quãng tám) xuyên suốt chuỗi nốt liên tiếp có cùng biến âm như người chơi thật, thay vì nhấp-nhả chuột ở từng nốt.
- **Khóa an toàn khi `Alt+Tab` (~10 ms):** Tự động dừng nhạc và nhả sạch toàn bộ phím/chuột trong ~10 ms ngay khi chuyển ra khỏi cửa sổ game, không bao giờ lo xả đạn nhầm hay gõ chữ loạn vào Discord/trình duyệt.
- **Kéo-thả trực tiếp file `.mid` / `.midi` (1 giây):** Thả thẳng file MIDI vào `DeltaForceHarmonica.exe` — bộ giải mã tích hợp sẵn tự đọc bản đồ tempo biến thiên, lọc bỏ trống, tách giai điệu chính, tự dịch quãng tám vào tầm kèn và ghi thẳng vào `config.json`.
- **Nạp nóng `config.json` & Chuẩn UTF-8:** Sửa `config.json` lưu lại rồi bấm **F8** (hoặc **F6 / F7**) là nhận bài mới ngay không cần tắt mở lại `.exe`. Tự ép bảng mã `CP65001` hiển thị mượt mọi tên bài tiếng Việt và chữ Hán/Nhật/Hàn.

---

## 📦 Tải bản chạy ngay tại [Releases] (Không cần cài Python)

> [!TIP]
> **Tải trực tiếp bản đóng gói sẵn:** Vào **[GitHub Releases (Bản mới nhất — v1.1.0)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)**. Chạy file `.exe` **không** cần cài Python hay VS Code.

1. Mở trang **[Releases](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)** (hoặc bấm mục **Releases** ở cột phải trang GitHub này).
2. Ở phần **Assets**, tải file **`DeltaForceHarmonica-v1.1.0-Windows.zip`**.
3. **Giải nén** toàn bộ thư mục ra máy (ví dụ `Desktop\DeltaForceHarmonica`).
4. Mở **`DeltaForceHarmonica.exe`** — file đã tích hợp sẵn `--uac-admin` nên Windows sẽ tự hiện bảng xin quyền **Administrator** (bắt buộc để game nhận được phím giả lập).
5. Vào *Delta Force*, chuyển sang giao diện cầm kèn **Harmonica**, click giữ focus ở cửa sổ game rồi bấm **F8** để phát!

> [!IMPORTANT]
> Luôn đặt `DeltaForceHarmonica.exe` và `config.json` nằm cạnh nhau trong cùng thư mục đã giải nén. **Không** chạy trực tiếp file EXE bên trong cửa sổ xem trước của file ZIP.

<details>
<summary><b>🐍 Muốn chạy trực tiếp từ mã nguồn Python? (Bấm để mở)</b></summary>

```bash
python -m pip install -r requirements.txt
python DeltaForceHarmonica.py
```
*(Nhớ mở CMD / PowerShell bằng quyền **Administrator** để gửi phím vào game).*
</details>

---

## 🗂️ Cấu trúc từng file trong dự án

| Tên file / Thư mục | Dành cho ai | Chức năng cụ thể |
| :--- | :--- | :--- |
| **[Releases (.zip / .exe)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)** | **Người chơi** | Gói chạy sẵn trên Windows (`DeltaForceHarmonica.exe` + `config.json`), giải nén là dùng ngay. |
| `config.json` | **Người chơi** | Lưu danh sách bài nhạc, phím tắt `F6`–`F9`, tốc độ phát, cờ bảo vệ Alt-Tab và sơ đồ phím/chuột. |
| `PROMPT_AI_THEM_BAI_HAT.txt` | **Người chơi** | Prompt song ngữ (Anh/Việt) kèm bảng 38 bán âm để nhờ ChatGPT/Gemini/Claude chuyển sheet/nhạc sang JSON. |
| `DeltaForceHarmonica.py` | **Người sửa code** | Toàn bộ mã nguồn gọn trong 1 file: bộ đếm nhịp MIDI, khóa bảo vệ Alt-Tab và bộ đọc `.mid` trực tiếp. |
| `requirements.txt` | **Người chạy `.py`** | Khai báo 2 thư viện `pydirectinput` và `pynput` khi chạy từ mã nguồn Python. |
| `build_exe.bat` | **Người đóng gói** | Script 1-click biên dịch `DeltaForceHarmonica.exe` (gắn UAC Admin) và nén gói `.zip` phát hành. |
| `tests/test_harmonica.py` | **Người phát triển** | Bộ 6 bài kiểm thử tự động kiểm tra đổi nhịp MIDI, nhả chuột an toàn, bảo vệ Alt-Tab và validate JSON. |
| `.github/workflows/release.yml` | **Hệ thống CI/CD** | GitHub Actions tự kiểm thử, biên dịch `.exe` Windows và xuất bản lên **Releases** khi đẩy tag mới. |

---

## 🎮 Phím tắt & Cơ chế bảo vệ trong game

| Phím mặc định | Tác dụng | Chi tiết hoạt động |
| :---: | :--- | :--- |
| **F6** | **Bài trước** | Lùi về bài nhạc liền trước trong `config.json` (tự dừng nếu đang phát). |
| **F7** | **Bài kế tiếp** | Chuyển sang bài nhạc kế tiếp trong `config.json` (tự dừng nếu đang phát). |
| **F8** | **Phát / Dừng** | Đếm ngược `startup_delay_seconds` rồi phát (tự nạp mới `config.json` nếu file vừa được sửa!). Khi dừng sẽ về đầu bài. |
| **F9** | **Thoát bot** | Ngắt phát tức thì, nhả sạch mọi phím/chuột đang giữ và đóng chương trình. |

### Các bài nhạc tích hợp sẵn
1. `Chuot Xin An` *(49 events — giai điệu nốt tự nhiên ngắn gọn, rất tiện để test nhanh phím kèn)*
2. `TAKEDISKRUSH - Full Sheet (Slowed)` *(572 events — bản phối dài nhiều quãng tám kết hợp `LEFT` + `MIDDLE`)*
3. `BÀI CA ĐAU KHỔ CỦA KẺ CÔ ĐƠN (寂寞的人伤心的歌)` *(266 events — đầy đủ chuyển quãng trầm/trung/cao)*

---

## 🎹 Sơ đồ phím kèn & Bảng cao độ 38 bán âm

Kèn Harmonica trong *Delta Force* ánh xạ 8 bậc âm giai Đô trưởng (`1`–`8`) vào hàng phím dưới (`z`–`,`), kết hợp 3 nút chuột để dịch quãng tám và thăng bán âm — tạo thành **hơn 3 quãng tám chromatic đầy đủ** (`-12` đến `+25` bán âm tính từ Đô trung C4):

| Số nốt | Phím mặc định | Cao độ gốc (Quãng giữa) | Độ lệch bán âm | Modifier chuột | Tác dụng biến đổi cao độ |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `"1"` | `z` | Đô (C4) | `0` | *(không bấm)* `[]` | Quãng tám giữa tự nhiên (`0` .. `+12`) |
| `"2"` | `x` | Rê (D4) | `+2` | `["MIDDLE"]` | **+1 bán âm** (nốt thăng `#`, ví dụ `"1"+MIDDLE` = C#) |
| `"3"` | `c` | Mi (E4) | `+4` | `["LEFT"]` | **-1 quãng tám** (`-12` bán âm, quãng trầm C3..B3) |
| `"4"` | `v` | Pha (F4) | `+5` | `["RIGHT"]` | **+1 quãng tám** (`+12` bán âm, quãng cao C5..C6) |
| `"5"` | `b` | Sol (G4) | `+7` | `["LEFT", "MIDDLE"]` | **-1 quãng tám + 1 bán âm** (`-11` bán âm, ví dụ C#3) |
| `"6"` | `n` | La (A4) | `+9` | `["RIGHT", "MIDDLE"]` | **+1 quãng tám + 1 bán âm** (`+13` bán âm) |
| `"7"` | `m` | Si (B4) | `+11` | — | *(Mẹo: mức `+12` và `+13` ưu tiên dùng `"8"` `[]` / `"8"` `["MIDDLE"]`)* |
| `"8"` | `,` | Đô cao (C5) | `+12` | `"REST"` + `[]` | Khoảng lặng nghỉ nhịp (bắt buộc để danh sách chuột rỗng `[]`) |

---

## 🎼 2 cách thêm bài nhạc mới

### Cách 1 — Kéo-thả trực tiếp file `.mid` / `.midi` (Nhanh nhất — 1 giây!)
1. Tải file `.mid` hoặc `.midi` của bài nhạc bất kỳ về máy.
2. **Kéo file `.mid` thả thẳng lên biểu tượng `DeltaForceHarmonica.exe`** (hoặc chạy lệnh `python DeltaForceHarmonica.py ten_bai.mid`).
3. Chương trình sẽ tự động đọc toàn bộ thay đổi tốc độ BPM (tempo map), loại bỏ kênh trống, tách giai điệu chính (skyline melody), tự dịch quãng tám vào tầm `[-12, +25]` giữ nguyên tông gốc và lưu bài mới thẳng vào `config.json`!

### Cách 2 — Dùng Prompt AI hoặc tự sửa `config.json`
1. Mở file `PROMPT_AI_THEM_BAI_HAT.txt`, sao chép phần **`[VI]`** gửi cho ChatGPT / Gemini / Claude kèm ảnh sheet nhạc, cảm âm, MIDI hoặc file âm thanh.
2. Mở `config.json` bằng Notepad hoặc VS Code (**không** dùng Microsoft Word).
3. Dán đoạn JSON bài mới vào bên trong `"songs": { ... }` (nhớ thêm dấu phẩy `,` sau dấu `]` của bài đứng trước) và lưu chuẩn **UTF-8**.
4. Bấm **F8** (hoặc **F6 / F7**) — bot tự nạp lại `config.json` ngay lập tức mà không cần khởi động lại!

**Ví dụ cấu trúc event:**
```json
"Bai Mau": [
    ["5", 0.25, 0.0, []],
    ["6", 0.25, 0.0, ["MIDDLE"]],
    ["2", 0.50, 0.0, ["RIGHT"]],
    ["REST", 0.50, 0.0, []]
]
```

> [!WARNING]
> Chuẩn JSON **không** hỗ trợ dòng chú thích (`#` hoặc `//`) và không cho phép dư dấu phẩy ở phần tử cuối cùng. Không xóa các trường gốc bắt buộc (`schema_version`, `settings`, `hotkeys`, `note_map`, `mouse_map`, `songs`).

---

## ⚙️ Tham chiếu chi tiết `config.json`

| Trường cấu hình | Mặc định | Ý nghĩa |
| :--- | :---: | :--- |
| `settings.speed_multiplier` | `1.0` | Hệ số tốc độ phát (`1.10` = nhanh hơn 10%, `0.85` = chậm hơn 15%; phạm vi `(0, 10]`). |
| `settings.startup_delay_seconds` | `1.0` | Số giây chờ đếm ngược (`0..30`) sau khi bấm **F8** trước khi phát nốt đầu tiên. |
| `settings.stop_on_focus_change` | `true` | Tự dừng và nhả sạch phím/chuột nếu cửa sổ đang chọn bị đổi (`Alt+Tab`). |
| `settings.game_window_keyword` | `""` *(tùy chọn)* | Nếu điền (ví dụ `"Delta Force"`), chỉ cho phép phát khi tiêu đề cửa sổ khớp từ khóa. |
| `settings.pydirectinput_pause_seconds` | `0.001` | Độ trễ nội bộ giữa mỗi lệnh `pydirectinput` (`0..1` giây). |
| `settings.failsafe` | `false` | Bật/tắt cơ chế đưa chuột vào góc màn hình để ngắt khẩn cấp của `pydirectinput`. |
| `settings.clear_console` | `true` | Xóa màn hình console trước khi vẽ lại bảng trạng thái. |
| `hotkeys.prev_song` | `"F6"` | Phím lùi bài (tùy chọn; tự gán `F6` nếu trống và chưa trùng phím khác). |
| `hotkeys.next_song` | `"F7"` | Phím chuyển bài kế tiếp (`F1`–`F12`, `ESC`, `SPACE`, `ENTER`, `TAB` hoặc 1 ký tự). |
| `hotkeys.play_pause` | `"F8"` | Phím phát / dừng bài hiện tại (kiêm tự kiểm tra nạp lại `config.json`). |
| `hotkeys.exit` | `"F9"` | Phím nhả toàn bộ input và thoát chương trình. *(Các phím tắt không được trùng nhau).* |

---

## 🛠️ Xử lý sự cố thường gặp

- **Bot đang chạy nhưng trong game không bấm phím:**
  1. Đảm bảo đã chạy bot bằng quyền **Administrator** (nếu thiếu quyền, bảng điều khiển của bot sẽ hiện dòng `CẢNH BÁO` ngay trên màn hình).
  2. Kiểm tra đã mở giao diện kèn Harmonica trong game và đã click vào cửa sổ *Delta Force* trước khi hết thời gian chờ `startup_delay_seconds`.
  3. Đối chiếu phím trong game có khớp với `note_map` (`z x c v b n m ,`) hay không.
- **Báo lỗi `config.json`:**
  - Cửa sổ console sẽ giữ nguyên trên màn hình và chỉ rõ **dòng/cột** bị sai cú pháp JSON hoặc **tên bài + số thứ tự event** bị sai nốt. Bạn chỉ cần sửa lại đúng vị trí đó, hoặc xóa file `config.json` bị hỏng đi để bot tự tạo lại file mặc định chuẩn.
- **Cảnh báo Windows SmartScreen khi mở file EXE:**
  - Các file `.exe` đóng gói bằng PyInstaller không mua chữ ký số thương mại thường hiện bảng xanh SmartScreen trong lần đầu mở (*More info → Run anyway* chỉ khi bạn tải từ đúng trang **[Releases](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases)** chính thức của dự án; hoặc bạn có thể mở trực tiếp mã nguồn `DeltaForceHarmonica.py` bằng Python). Không tắt Windows Defender một cách tùy tiện.

---

<div align="center">

**Created and arranged by [huuhoa43](https://github.com/huuhoa44)**  
*This is a fan-made tool and is not affiliated with, sponsored by, or endorsed by Delta Force.*

</div>
