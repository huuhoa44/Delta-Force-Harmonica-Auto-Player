# Delta Force Harmonica Auto Player

[English](#english) | [Tiếng Việt](#tiếng-việt)

---

<a id="english"></a>
# EN English

**Credit:** huuhoa43

An automated tool to play the harmonica in *Delta Force* with zero-drift MIDI timing, smooth mouse-modifier holding, Alt-Tab safety stop, hot-reloadable configuration, and 1-step `.mid` file import.

## 1. Included Files
- **DeltaForceHarmonica.exe**: The packaged executable (if provided in Releases, or built via `build_exe.bat`).
- **config.json**: Configuration file for settings, hotkeys, key mapping, and the song playlist.
- **DeltaForceHarmonica.py**: The single-file Python source code.
- **PROMPT_AI_THEM_BAI_HAT.txt**: A ready-to-use prompt to ask AI to convert sheet music/audio/MIDI into song JSON.
- **requirements.txt** & **build_exe.bat**: Dependencies list and 1-click PyInstaller build script (with `--uac-admin`).
- **README.md**: This documentation.

> **Note:** Keep the EXE (or `.py` script) and `config.json` in the same folder. Extract the ZIP archive before running; do not run the EXE directly from inside a ZIP preview window.

## 2. How to Run
### Option A — Run the EXE (Recommended for players)
1. Extract all files into a folder, e.g., `Desktop\DeltaForceHarmonica`.
2. Ensure `DeltaForceHarmonica.exe` and `config.json` are next to each other.
3. Run `DeltaForceHarmonica.exe` (as **Administrator** so inputs reach the game).
4. Open *Delta Force* and switch to the in-game Harmonica input interface.
5. Use the hotkeys below to browse and play songs.

### Option B — Run from Python source
```bash
python -m pip install -r requirements.txt
python DeltaForceHarmonica.py
```

## 3. In-Game Usage & Hotkeys
- Keep the bot running, switch focus into *Delta Force* (harmonica UI), then press Play:
  - **F6**: Previous song.
  - **F7**: Next song.
  - **F8**: Play / Stop the current song (automatically reloads `config.json` if you edited and saved it!).
  - **F9**: Exit the program.
- **Alt-Tab Safety Guard (`stop_on_focus_change`):** Enabled by default. If you `Alt+Tab` out of the game while a song is playing, the bot immediately stops and releases all mouse/keyboard buttons within ~10 ms so it never fires weapons or types into Discord/browsers.

## 4. Adding New Songs
### Method 1 — Drag & Drop a `.mid` / `.midi` File (Fastest, 1 second!)
- Drag one or more `.mid` / `.midi` files directly onto `DeltaForceHarmonica.exe` (or run `python DeltaForceHarmonica.py your_song.mid`).
- The built-in MIDI parser reads the exact tempo map, extracts the melody line, auto-transposes it into the 3-octave harmonica range, and saves the new song straight into `config.json`!

### Method 2 — Ask AI or Edit `config.json` Manually
1. Open `PROMPT_AI_THEM_BAI_HAT.txt`, copy the prompt, and send it to an AI along with your sheet music, MIDI, or audio.
2. Paste the returned song entry inside the `"songs"` object in `config.json` and save as **UTF-8**.
3. Press **F8** (or **F6/F7**) — the bot hot-reloads `config.json` automatically without restarting!

**Event format:**
```json
["5", 0.25, 0.0, ["MIDDLE"]]
```
- `"5"`: Note `"1"`–`"8"` from `note_map`, or `"REST"` for silence (`"REST"` must use `[]`).
- `0.25`: Hold duration in seconds.
- `0.0`: Gap duration after the note in seconds.
- `["MIDDLE"]`: Mouse modifiers held (`"LEFT"` = -1 octave, `"MIDDLE"` = +1 semitone, `"RIGHT"` = +1 octave; combinable e.g. `["LEFT", "MIDDLE"]`).

## 5. Configuration Reference (`config.json`)
- `settings.speed_multiplier`: `1.00` = original speed; `1.10` = 10% faster; `0.90` = 10% slower.
- `settings.startup_delay_seconds`: Countdown (seconds) after pressing Play before the first note starts.
- `settings.pydirectinput_pause_seconds`: Internal pause per `pydirectinput` call (default `0.001`).
- `settings.failsafe`: Enable/disable `pydirectinput` corner failsafe.
- `settings.clear_console`: Clear console screen when refreshing status.
- `settings.stop_on_focus_change`: Automatically stop playback if window focus changes (`true` by default).
- `settings.game_window_keyword`: Optional window title filter (e.g. `"Delta Force"`) if you want playback restricted strictly to a matching window title.
- `hotkeys`: Customize `prev_song` (optional, default `F6`), `next_song`, `play_pause`, and `exit`. Supports `F1`–`F12`, `ESC`, `SPACE`, `ENTER`, `TAB`, or a single printable character.

## 6. Troubleshooting
- **Bot runs but doesn't press keys in-game:** Run the bot as **Administrator** (the console displays a warning if Admin privileges are missing), verify you are in the harmonica interface, and keep focus on the game window before `startup_delay_seconds` finishes.
- **Invalid `config.json`:** The console stays open and shows the exact line/column or event number causing the error. Fix the missing comma/quote or delete `config.json` to let the bot recreate the default file.

## 7. Credits
Created and arranged by **huuhoa43**.
*This is a fan-made tool, not affiliated with, sponsored by, or endorsed by Delta Force.*

---
---

<a id="tiếng-việt"></a>
# 🇻🇳 Tiếng Việt

**Credit:** huuhoa43

Công cụ tự động thổi kèn Harmonica trong game *Delta Force* — chuẩn nhịp MIDI không trôi thời gian, giữ chuột mượt giữa các nốt, tự dừng an toàn khi `Alt+Tab`, tự nạp lại `config.json` nóng và hỗ trợ kéo-thả trực tiếp file `.mid`.

## 1. Các file trong dự án
- **DeltaForceHarmonica.exe**: File chạy trực tiếp (nếu tải từ bản đóng gói hoặc tự build bằng `build_exe.bat`).
- **config.json**: Cấu hình tốc độ, hotkey, ánh xạ phím/chuột và danh sách bài nhạc.
- **DeltaForceHarmonica.py**: Mã nguồn Python gọn trong 1 file duy nhất.
- **PROMPT_AI_THEM_BAI_HAT.txt**: Prompt mẫu đầy đủ bảng cao độ bán âm để nhờ AI chuyển bản nhạc sang JSON.
- **requirements.txt** & **build_exe.bat**: Danh sách thư viện và script đóng gói `.exe` 1-click (tích hợp sẵn `--uac-admin`).
- **README.md**: Tài liệu hướng dẫn này.

> **Lưu ý:** Luôn đặt file EXE (hoặc `.py`) và `config.json` nằm cạnh nhau trong cùng một thư mục. Hãy giải nén file ZIP trước khi chạy, không mở trực tiếp bên trong cửa sổ xem trước ZIP.

## 2. Cách chạy chương trình
### Cách A — Chạy file EXE (Khuyến nghị)
1. Giải nén bộ file vào một thư mục (ví dụ `Desktop\DeltaForceHarmonica`).
2. Mở `DeltaForceHarmonica.exe` bằng quyền **Administrator** (nếu build bằng `build_exe.bat`, Windows sẽ tự hỏi quyền Admin khi mở).
3. Mở *Delta Force* và vào giao diện cầm kèn Harmonica.
4. Dùng các phím tắt ở mục 3 để chọn bài và phát nhạc.

### Cách B — Chạy từ mã nguồn Python
```bash
python -m pip install -r requirements.txt
python DeltaForceHarmonica.py
```

## 3. Sử dụng trong game & Phím tắt
- Để bot chạy nền, click vào cửa sổ *Delta Force* (giao diện kèn) rồi bấm phím tắt:
  - **F6**: Lùi về bài trước.
  - **F7**: Chuyển sang bài kế tiếp.
  - **F8**: Phát / Dừng bài hiện tại (tự động nạp lại `config.json` nếu bạn vừa sửa và lưu file!).
  - **F9**: Thoát chương trình.
- **Bảo vệ chống bấm nhầm khi Alt-Tab (`stop_on_focus_change`):** Mặc định **BẬT**. Khi đang phát nhạc mà bạn `Alt+Tab` ra ngoài (sang Discord, trình duyệt, Desktop...), bot sẽ tự động dừng và nhả toàn bộ nút chuột/bàn phím trong ~10 ms để không bao giờ click nhầm hay xả đạn.

## 4. Thêm bài nhạc mới
### Cách 1 — Kéo-thả trực tiếp file `.mid` / `.midi` (Nhanh nhất — 1 giây!)
- Kéo một hoặc nhiều file `.mid` / `.midi` thả thẳng vào `DeltaForceHarmonica.exe` (hoặc chạy `python DeltaForceHarmonica.py ten_bai.mid`).
- Chương trình tự động đọc tempo map chuẩn từ MIDI, tách giai điệu chính, tự dịch quãng tám vào đúng tầm 3 quãng tám của kèn Harmonica và lưu thẳng bài mới vào `config.json`!

### Cách 2 — Nhờ AI tạo hoặc tự thêm vào `config.json`
1. Mở file `PROMPT_AI_THEM_BAI_HAT.txt`, sao chép toàn bộ prompt gửi cho AI kèm sheet nhạc, MIDI hoặc nguồn âm thanh.
2. Dán đoạn JSON bài mới vào bên trong mục `"songs"` của `config.json` và lưu chuẩn **UTF-8**.
3. Bấm ngay **F8** (hoặc **F6/F7**) — bot sẽ tự nạp bài mới mà không cần tắt đi mở lại!

**Cấu trúc mỗi event:**
```json
["5", 0.25, 0.0, ["MIDDLE"]]
```
- `"5"`: Số nốt `"1"`–`"8"` trong `note_map`, hoặc `"REST"` để nghỉ (`"REST"` bắt buộc đi với `[]`).
- `0.25`: Thời gian giữ nốt (`hold`, giây).
- `0.0`: Khoảng nghỉ sau nốt (`gap`, giây).
- `["MIDDLE"]`: Nút chuột giữ kèm (`"LEFT"` = hạ 1 quãng tám, `"MIDDLE"` = tăng 1 bán âm, `"RIGHT"` = tăng 1 quãng tám; có thể gộp như `["LEFT", "MIDDLE"]`).

## 5. Giải thích các trường trong `config.json`
- `settings.speed_multiplier`: `1.00` = tốc độ gốc; `1.10` = nhanh hơn 10%; `0.90` = chậm hơn 10%.
- `settings.startup_delay_seconds`: Số giây chờ sau khi bấm `F8` trước khi thổi nốt đầu tiên.
- `settings.pydirectinput_pause_seconds`: Độ trễ nhỏ giữa mỗi lệnh `pydirectinput` (mặc định `0.001`).
- `settings.failsafe`: Bật/tắt failsafe góc màn hình của `pydirectinput`.
- `settings.clear_console`: Xóa màn hình console khi làm mới bảng trạng thái.
- `settings.stop_on_focus_change`: Tự dừng phát khi chuyển sang cửa sổ khác (`true` mặc định).
- `settings.game_window_keyword`: Từ khóa tên cửa sổ tùy chọn (ví dụ `"Delta Force"`) nếu bạn muốn khóa cứng chỉ cho phép phát trong cửa sổ game.
- `hotkeys`: Tùy chỉnh `prev_song` (mặc định `F6`), `next_song`, `play_pause` và `exit`. Hỗ trợ `F1`–`F12`, `ESC`, `SPACE`, `ENTER`, `TAB` hoặc 1 ký tự đơn.

## 6. Xử lý sự cố thường gặp
- **Bot chạy nhưng trong game không ăn phím:** Hãy chạy bot bằng quyền **Administrator** (trên màn hình bot sẽ hiện dòng cảnh báo nếu thiếu quyền Admin), kiểm tra đã mở giao diện kèn trong game và đã click vào cửa sổ game trước khi hết `startup_delay_seconds`.
- **Lỗi cú pháp `config.json`:** Cửa sổ console sẽ giữ nguyên trên màn hình và chỉ rõ số dòng/cột hoặc số thứ tự event bị sai để bạn sửa lại (hoặc xóa `config.json` để bot tự khôi phục bản mặc định).

## 7. Credit
Created and arranged by **huuhoa43**.
*Đây là công cụ fan-made, không liên kết với và không được Delta Force bảo trợ/chứng thực.*
