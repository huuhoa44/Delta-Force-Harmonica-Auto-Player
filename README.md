# Delta Force Harmonica Auto Player

[![Latest Release](https://img.shields.io/github/v/release/huuhoa44/Delta-Force-Harmonica-Auto-Player?label=Releases&color=brightgreen)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-0078D6)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)](DeltaForceHarmonica.py)
[![Credit](https://img.shields.io/badge/Credit-huuhoa43-orange)](https://github.com/huuhoa44)

[🇻🇳 Tiếng Việt](#tiếng-việt) | [🇬🇧 English](#english) | [📦 Tải bản chạy ngay / Releases](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)

---

<a id="tiếng-việt"></a>
# 🇻🇳 Tiếng Việt

**Tác giả / Credit:** `huuhoa43`

Công cụ tự động thổi kèn Harmonica trong *Delta Force* với bộ đếm nhịp MIDI không trôi thời gian, giữ nút chuột liền mạch giữa các nốt, tự động ngắt trong ~10 ms khi `Alt+Tab` ra ngoài game, tự nạp nóng `config.json` và hỗ trợ kéo-thả trực tiếp file `.mid`.

## 📦 Tải bản chạy ngay tại [Releases] (Không cần cài Python)

> 👉 **Truy cập trang tải chính thức:** **[GitHub Releases — Bản mới nhất](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)**

1. Mở mục **[Releases](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)** ở khung bên phải trang GitHub (hoặc bấm vào link trên).
2. Tại phần **Assets**, tải gói **`DeltaForceHarmonica-v1.1.0-Windows.zip`**.
3. **Giải nén** toàn bộ thư mục ra máy (ví dụ `Desktop\DeltaForceHarmonica` — giữ `DeltaForceHarmonica.exe` và `config.json` nằm cạnh nhau, không chạy trực tiếp bên trong cửa sổ xem trước file ZIP).
4. Mở **`DeltaForceHarmonica.exe`** (bản đóng gói đã gắn sẵn cờ `--uac-admin` nên Windows sẽ tự hỏi quyền **Administrator** để gửi phím vào game).
5. Vào *Delta Force* → mở giao diện cầm kèn Harmonica → bấm **F8** để thưởng thức!

---

## 🗂️ Cấu trúc từng file trong dự án

| Tên file / Thư mục | Dành cho ai | Chức năng cụ thể |
| :--- | :--- | :--- |
| **[Releases (.zip / .exe)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases)** | Người chơi | Bộ chạy sẵn trên Windows, tải về giải nén là dùng ngay không cần cài đặt Python. |
| `config.json` | Người chơi | Chứa danh sách bài nhạc, phím tắt (`F6`–`F9`), tốc độ phát và ánh xạ phím kèn (`1..8` → `z..,`). |
| `PROMPT_AI_THEM_BAI_HAT.txt` | Người chơi | Prompt kèm bảng cao độ 38 bán âm chuẩn của kèn để nhờ ChatGPT/Gemini/Claude chuyển sheet/nhạc sang JSON. |
| `DeltaForceHarmonica.py` | Người sửa code | Toàn bộ mã nguồn gọn trong 1 file: bộ phát nhạc chống trôi nhịp, khóa bảo vệ Alt-Tab và bộ giải mã `.mid`. |
| `requirements.txt` | Người chạy `.py` | Khai báo 2 thư viện điều khiển phím/chuột (`pydirectinput`, `pynput`) khi chạy từ mã nguồn Python. |
| `build_exe.bat` | Người đóng gói | Script 1-click biên dịch `DeltaForceHarmonica.exe` (tích hợp UAC Admin) và đóng gói file `.zip` phát hành. |
| `tests/test_harmonica.py` | Người phát triển | Bộ 6 bài kiểm thử tự động kiểm tra parser MIDI, nhả chuột an toàn, bảo vệ Alt-Tab và cấu hình JSON. |
| `.github/workflows/release.yml` | Hệ thống CI/CD | Tự động chạy kiểm thử, biên dịch `.exe` sạch trên máy chủ GitHub và đăng lên mục **Releases** khi gắn tag mới. |

---

## 🎮 Phím tắt & Cơ chế an toàn trong game

| Phím mặc định | Tác dụng | Ghi chú thực tế |
| :---: | :--- | :--- |
| **F6** | Lùi về bài trước | Xoay vòng ngược danh sách bài hát trong `config.json`. |
| **F7** | Chuyển sang bài kế tiếp | Xoay vòng xuôi danh sách bài hát; tự dừng bài đang phát nếu có. |
| **F8** | Phát / Dừng bài hiện tại | Tự động nạp lại `config.json` nếu bạn vừa chỉnh sửa và lưu file! |
| **F9** | Thoát chương trình | Ngắt phát ngay lập tức, nhả toàn bộ phím/chuột và đóng bot. |

- **Bảo vệ chống bắn nhầm khi `Alt+Tab` (`stop_on_focus_change: true`):** Ngay khi bạn `Alt+Tab` ra khỏi cửa sổ game (sang Discord, trình duyệt, Desktop...), bot tự ngắt và nhả sạch chuột trái/phải trong vòng **~10 ms**. Ngoài ra, nếu hết thời gian đếm ngược mà bạn vẫn đang để chuột ở chính cửa sổ CMD của bot, bot sẽ tự hủy phát chứ không tự gõ phím bậy.
- **Giữ chuột thông minh & tách nốt lặp:** Các đoạn giữ `MIDDLE` (+1 bán âm) hoặc `LEFT`/`RIGHT` (±1 quãng tám) xuyên suốt nhiều nốt được giữ chuột liền mạch như người chơi thật; các nốt trùng phím liền kề (`gap = 0`) tự động có khoảng nhả `14 ms` để game ở 60 FPS không gộp 2 nốt thành 1.

---

## 🎵 2 cách thêm bài nhạc mới

### Cách 1 — Kéo-thả trực tiếp file `.mid` / `.midi` (1 giây, chính xác tuyệt đối)
- Tải file MIDI của bài hát bạn thích trên mạng về máy.
- **Kéo file `.mid` thả thẳng đè lên biểu tượng `DeltaForceHarmonica.exe`** (hoặc gõ lệnh `python DeltaForceHarmonica.py ten_bai.mid`).
- Bot tự đọc toàn bộ bản đồ nhịp (tempo map), lọc bỏ kênh trống, trích giai điệu chính, tự dịch quãng tám vào đúng tầm 3 quãng tám của kèn Harmonica và chèn bài mới vào cuối `config.json`!

### Cách 2 — Dùng Prompt AI hoặc tự biên tập trong `config.json`
1. Sao chép nội dung file `PROMPT_AI_THEM_BAI_HAT.txt` gửi cho AI kèm sheet nhạc, file MIDI hoặc bản thu rõ nét.
2. Mở `config.json` bằng Notepad / VS Code, dán bài mới vào bên trong mục `"songs": { ... }` và lưu chuẩn **UTF-8**.
3. Không cần tắt bot — quay lại game bấm **F8** (hoặc **F6/F7**), bot sẽ tự nhận bài mới ngay lập tức.

**Định dạng mỗi nốt (event):**
```json
["5", 0.25, 0.0, ["MIDDLE"]]
```
- `"5"`: Nốt `"1"`–`"8"` (ứng với `C, D, E, F, G, A, B, C5`) hoặc `"REST"` để nghỉ lặng (`"REST"` luôn đi với `[]`).
- `0.25`: Thời gian giữ phím (`hold`, tính bằng giây).
- `0.0`: Khoảng nghỉ sau khi nhả phím (`gap`, tính bằng giây).
- `["MIDDLE"]`: Modifier chuột giữ kèm (`"LEFT"` = hạ 1 quãng tám, `"MIDDLE"` = thăng 1 bán âm, `"RIGHT"` = tăng 1 quãng tám; gộp được như `["LEFT", "MIDDLE"]`).

---

## ⚙️ Tham chiếu cấu hình `config.json`

- `settings.speed_multiplier`: Tốc độ phát (`1.0` = chuẩn gốc, `1.15` = nhanh hơn 15%, `0.85` = chậm hơn 15%).
- `settings.startup_delay_seconds`: Thời gian đếm ngược (giây) sau khi bấm `F8` để kịp chuẩn bị trước nốt đầu tiên.
- `settings.stop_on_focus_change`: Tự dừng phát khi chuyển sang cửa sổ khác (`true` mặc định).
- `settings.game_window_keyword`: Từ khóa tiêu đề cửa sổ tùy chọn (ví dụ `"Delta Force"`) nếu muốn khóa cứng chỉ phát khi cửa sổ khớp tên.
- `settings.pydirectinput_pause_seconds`: Độ trễ nội bộ mỗi lệnh `SendInput` (mặc định `0.001`).
- `hotkeys`: Đổi phím `prev_song`, `next_song`, `play_pause`, `exit` (`F1`–`F12`, `ESC`, `SPACE`, `ENTER`, `TAB` hoặc 1 ký tự đơn, không trùng nhau).

---

## 📋 Lịch sử phiên bản (Release Changelog)

### `v1.1.0`
- **Sửa lỗi nhịp & âm thanh:** Khử trôi nhịp tích lũy ở các bản nhạc dài >500 nốt (không còn mất khoảng nghỉ `gap`), giữ modifier chuột liên tục qua chuỗi nốt cùng cao độ biến âm, và tách sườn nhả phím `14 ms` cho nốt lặp cùng phím.
- **An toàn & Tiện dụng:** Thêm khóa bảo vệ `Alt+Tab` (`stop_on_focus_change`), chặn tự gõ vào cửa sổ console của bot, cảnh báo thiếu quyền Admin, giữ cửa sổ mở khi JSON lỗi để đọc rõ số dòng/cột, tự nạp nóng `config.json`, và thêm phím **F6** lùi bài.
- **Nhập MIDI & Đóng gói:** Tích hợp bộ chuyển đổi `.mid`/`.midi` trực tiếp không cần thư viện ngoài; tự động hóa đóng gói `.exe` + `.zip` lên **GitHub Releases**.

---
---

<a id="english"></a>
# 🇬🇧 English

**Author / Credit:** `huuhoa43`

An automated Harmonica player for *Delta Force* featuring a zero-drift MIDI clock, continuous mouse-modifier holding, ~10 ms `Alt+Tab` focus-loss safety stop, live `config.json` hot-reloading, and drag-and-drop `.mid` song import.

## 📦 Pre-built Download — [Releases] (No Python Needed)

> 👉 **Official Download Page:** **[GitHub Releases — Latest Build](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)**

1. Open the **[Releases](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases/latest)** section on the right sidebar of GitHub (or click the link above).
2. Under **Assets**, download **`DeltaForceHarmonica-v1.1.0-Windows.zip`**.
3. **Extract** the ZIP into a folder (e.g., `Desktop\DeltaForceHarmonica` — keep `DeltaForceHarmonica.exe` and `config.json` in the same folder; do not launch from inside a ZIP preview).
4. Run **`DeltaForceHarmonica.exe`** (built with `--uac-admin`, so Windows automatically prompts for **Administrator** access required by the game).
5. Open *Delta Force* → enter the in-game Harmonica UI → press **F8** to play!

---

## 🗂️ Repository File Guide

| File / Folder | Audience | Specific Role |
| :--- | :--- | :--- |
| **[Releases (.zip / .exe)](https://github.com/huuhoa44/Delta-Force-Harmonica-Auto-Player/releases)** | Players | Standalone Windows bundle — extract and run without installing Python. |
| `config.json` | Players | Stores your song playlist, `F6`–`F9` hotkeys, playback speed, and key mappings (`1..8` → `z..,`). |
| `PROMPT_AI_THEM_BAI_HAT.txt` | Players | Structured AI prompt with the full 38-semitone mapping table to convert sheet music/audio into JSON. |
| `DeltaForceHarmonica.py` | Developers | Single-file Python source: zero-drift scheduler, Alt-Tab focus guard, and pure-stdlib `.mid` parser. |
| `requirements.txt` | Python Users | Pins `pydirectinput` and `pynput` for running directly from Python source. |
| `build_exe.bat` | Maintainers | One-click PyInstaller script producing the UAC-Admin `.exe` and release `.zip` archive. |
| `tests/test_harmonica.py` | Developers | Automated unit tests covering MIDI tempo changes, focus-loss release, and schema validation. |
| `.github/workflows/release.yml` | CI/CD | Automatically tests, compiles the Windows `.exe`, and publishes assets to **GitHub Releases** on tag push. |

---

## 🎮 Controls & Safety Features

- **F6**: Previous song | **F7**: Next song | **F8**: Play / Stop (auto-reloads `config.json` if modified!) | **F9**: Exit.
- **Alt-Tab Safety Guard (`stop_on_focus_change: true`):** Immediately halts playback and releases all mouse/keyboard buttons within ~10 ms if window focus leaves the game, preventing accidental weapon fire or typing into Discord.
- **Drag-and-Drop `.mid` Import:** Drop any `.mid` / `.midi` file directly onto `DeltaForceHarmonica.exe` (or run `python DeltaForceHarmonica.py song.mid`) to extract the melody, auto-transpose into the 3-octave harmonica range, and save straight to `config.json`.

### Run from Python Source
```bash
python -m pip install -r requirements.txt
python DeltaForceHarmonica.py
```

---

## Credits & Disclaimer
Created and arranged by **huuhoa43**.
*This is a fan-made project and is not affiliated with, sponsored by, or endorsed by Delta Force.*
