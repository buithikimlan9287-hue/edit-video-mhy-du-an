# Cài đặt dự án Edit video MHY trên máy mới (Windows hoặc Mac)

Hai kho công khai (tải không cần đăng nhập):
- Dự án: https://github.com/buithikimlan9287-hue/edit-video-mhy-du-an
- Skill: https://github.com/buithikimlan9287-hue/edit-video-mhy-skills

## A. Windows
1. Cài: `winget install Git.Git GitHub.cli Gyan.FFmpeg astral-sh.uv`
2. Tải về:
   - `git clone https://github.com/buithikimlan9287-hue/edit-video-mhy-du-an "D:\Edit video MHY"`
   - `git clone https://github.com/buithikimlan9287-hue/edit-video-mhy-skills "$HOME\.claude\skills"` (nếu thư mục skills đã có thì hỏi người dùng trước, không ghi đè)
3. Môi trường (trong `D:\Edit video MHY`): `uv venv --python 3.12 .venv` rồi `uv pip install --python .venv\Scripts\python.exe vieneu faster-whisper yt-dlp soxr "tokenizers<1"`
4. Chạy python: `.venv\Scripts\python.exe -I -X utf8 <script>`; đặt `HF_HOME=D:\Edit video MHY\.tools\hf`, `HF_HUB_DISABLE_XET=1`.

## B. Mac
1. Cài Homebrew (brew.sh) rồi: `brew install git gh ffmpeg uv`
2. Tải về:
   - `git clone https://github.com/buithikimlan9287-hue/edit-video-mhy-du-an "$HOME/Edit video MHY"`
   - `git clone https://github.com/buithikimlan9287-hue/edit-video-mhy-skills "$HOME/.claude/skills"` (nếu đã có thư mục skills thì hỏi người dùng trước, không ghi đè)
3. Môi trường (trong `~/Edit video MHY`): `uv venv --python 3.12 .venv` rồi `uv pip install --python .venv/bin/python vieneu faster-whisper yt-dlp soxr "tokenizers<1"`
4. Chạy python: `.venv/bin/python -I -X utf8 <script>`; `export HF_HUB_DISABLE_XET=1`.
5. **Đổi đường dẫn khi đọc tài liệu/skill** (viết theo Windows): `D:\Edit video MHY` → `~/Edit video MHY`; `.venv\Scripts\python.exe` → `.venv/bin/python`; `$HOME\.claude\skills` → `~/.claude/skills`; lệnh PowerShell → lệnh zsh tương đương; `C:\Users\<user>\Downloads` → `~/Downloads`.

## C. Cả hai máy
- Tạo file `~/.claude/CLAUDE.md` (Windows: `%USERPROFILE%\.claude\CLAUDE.md`) nếu chưa có, nội dung:
  ```
  Ở MỖI phiên chat mới, việc ĐẦU TIÊN là đọc và tuân thủ skill nep-lam-viec.
  @~/.claude/skills/nep-lam-viec/SKILL.md
  ```
- Đăng nhập GitHub để push: `gh auth login` (tài khoản `buithikimlan9287-hue`). Mỗi lần xong tác vụ: `git add -A`, `commit`, `push` ở CẢ 2 kho (xem nep-lam-viec).
- **Không có trên GitHub, chép tay** (USB / AirDrop / LocalSend): `giong_toi/` (giọng mẫu), `Video cần edit/` (video gốc), `output/` nếu muốn xem lại bản đã dựng.
- Nhận video từ điện thoại: LocalSend (giữ nguyên chất lượng, không gửi qua Zalo).
- Xong tải: mở Claude ở thư mục dự án, đọc `nhat_ky_lam_viec.md` để biết đang làm tới đâu.
