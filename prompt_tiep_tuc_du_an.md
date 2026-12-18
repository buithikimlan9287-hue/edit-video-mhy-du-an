# Prompt dán vào Claude trên máy mới để tiếp tục dự án

Mở Claude (app hoặc Claude Code) trên máy mới, rồi dán nguyên khối tương ứng bên dưới.

## Windows
```
Mình đang làm dự án "Edit video MHY" (dựng video TikTok/Facebook bán yến sào Mộc Hương, dùng GIỌNG THẬT của mình, không giọng AI). Mình vừa đổi máy tính (Windows) và cần bạn cài đặt rồi làm tiếp. Hãy làm lần lượt, hỏi mình trước nếu có gì sẽ ghi đè file có sẵn:
1. Cài Git, GitHub CLI, FFmpeg, uv bằng winget nếu còn thiếu.
2. Tải 2 kho công khai: https://github.com/buithikimlan9287-hue/edit-video-mhy-du-an về "D:\Edit video MHY" và https://github.com/buithikimlan9287-hue/edit-video-mhy-skills về "%USERPROFILE%\.claude\skills".
3. Đọc file cai_dat_may_moi.md trong kho dự án rồi làm đúng mục A (Windows) + mục C: tạo môi trường Python .venv, cài thư viện, tạo ~/.claude/CLAUDE.md.
4. Đọc skill nep-lam-viec, skill edit-video-mhy (SKILL.md) và nhat_ky_lam_viec.md, rồi tóm tắt cho mình 5 dòng: đã làm tới đâu, việc dang dở là gì.
Trả lời tiếng Việt, tối đa 3–5 dòng mỗi lần. Xong mỗi tác vụ phải commit + push lên GitHub (kho công khai: không ghi thông tin riêng tư). Chưa làm việc nào khác khi mình chưa dặn.
```

## Mac
```
Mình đang làm dự án "Edit video MHY" (dựng video TikTok/Facebook bán yến sào Mộc Hương, dùng GIỌNG THẬT của mình, không giọng AI). Mình vừa đổi sang máy Mac và cần bạn cài đặt rồi làm tiếp. Hãy làm lần lượt, hỏi mình trước nếu có gì sẽ ghi đè file có sẵn:
1. Kiểm tra Homebrew (nếu chưa có thì hướng dẫn mình cài), rồi `brew install git gh ffmpeg uv`.
2. Tải 2 kho công khai: https://github.com/buithikimlan9287-hue/edit-video-mhy-du-an về "~/Edit video MHY" và https://github.com/buithikimlan9287-hue/edit-video-mhy-skills về "~/.claude/skills".
3. Đọc file cai_dat_may_moi.md trong kho dự án rồi làm đúng mục B (Mac) + mục C: tạo .venv bằng uv, cài thư viện, tạo ~/.claude/CLAUDE.md. Tài liệu/skill viết theo Windows nên khi đọc hãy đổi đường dẫn theo bảng ở mục B.5 (D:\Edit video MHY → ~/Edit video MHY, .venv\Scripts\python.exe → .venv/bin/python, PowerShell → zsh).
4. Đọc skill nep-lam-viec, skill edit-video-mhy (SKILL.md) và nhat_ky_lam_viec.md, rồi tóm tắt cho mình 5 dòng: đã làm tới đâu, việc dang dở là gì.
Trả lời tiếng Việt, tối đa 3–5 dòng mỗi lần. Xong mỗi tác vụ phải commit + push lên GitHub (kho công khai: không ghi thông tin riêng tư). Chưa làm việc nào khác khi mình chưa dặn.
```

## Sau khi cài xong, mình sẽ chép tay sang máy mới
`giong_toi/`, `Video cần edit/` (và `output/` nếu cần) — không có trên GitHub vì quá nặng và riêng tư.
