# Cài đặt trên máy tính mới

1. Cài: Git (git-scm.com), GitHub CLI (`winget install GitHub.cli`), FFmpeg (`winget install Gyan.FFmpeg`), uv (`winget install astral-sh.uv`), Claude app.
2. Đăng nhập GitHub (cùng tài khoản buithikimlan9287-hue): `gh auth login` → GitHub.com → HTTPS → Login with a web browser.
3. Tải 2 kho về (đúng 2 thư mục này):
   - `gh repo clone buithikimlan9287-hue/edit-video-mhy-du-an "D:\Edit video MHY"`
   - `gh repo clone buithikimlan9287-hue/edit-video-mhy-skills "$HOME\.claude\skills"`
4. Tạo môi trường Python (trong `D:\Edit video MHY`):
   - `uv venv --python 3.12 .venv`
   - `uv pip install --python .venv\Scripts\python.exe vieneu faster-whisper yt-dlp soxr "tokenizers<1"`
   - Đặt `HF_HOME=D:\Edit video MHY\.tools\hf` và `HF_HUB_DISABLE_XET=1` khi chạy.
5. Chép bằng USB/LocalSend các thư mục KHÔNG có trên GitHub: `giong_toi`, `Video cần edit`, `output` (nếu cần).
6. Mở Claude app, chọn thư mục `D:\Edit video MHY`, nhắn: "đọc nhật ký rồi làm tiếp".

Lần sau muốn cập nhật: `git pull` (máy mới) / `git push` (máy cũ) trong từng thư mục.
