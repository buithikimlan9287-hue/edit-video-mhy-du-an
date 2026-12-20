# Nhật ký làm việc

## 2026-12-16 22:16 — Tạo skill "nếp làm việc"
- Yêu cầu: tạo skill nếp làm việc, mọi phiên chat mới phải đọc đầu tiên; mỗi lần chat xong ghi chú vào file md.
- Đã làm:
  - Tạo skill `nep-lam-viec` (giao tiếp tiếng Việt, quy tắc file, cấu hình venv/video, báo cáo cuối việc).
  - Tạo `CLAUDE.md` toàn cục, tự nạp skill ở mọi phiên mới.
  - Thêm quy tắc bắt buộc ghi nhật ký vào file này sau mỗi lượt chat.
- File tạo/sửa:
  - `$HOME\.claude\skills\nep-lam-viec\SKILL.md`
  - `$HOME\.claude\CLAUDE.md`
  - `D:\Edit video MHY\nhat_ky_lam_viec.md`
- Còn dang dở / việc tiếp theo: người dùng bổ sung quy tắc riêng vào mục 6 của skill nếu muốn.

## 2026-12-16 — Cách dùng Claude Code tiết kiệm token
- Yêu cầu: liệt kê cách dùng Claude Code ít tốn token nhất.
- Đã làm: trả lời danh sách mẹo (xem lại trong chat): /clear khi đổi việc, /compact khi phiên dài, chọn model/effort thấp cho việc đơn giản, prompt cụ thể kèm đường dẫn file, giữ CLAUDE.md/skill ngắn, tắt connector không dùng, hạn chế subagent, không dán log/file lớn, gộp yêu cầu vào một tin nhắn.
- File tạo/sửa: không (chỉ nhật ký này).
- Còn dang dở / việc tiếp theo: có thể đưa các mẹo này vào nếp làm việc nếu người dùng muốn.

## 2026-12-16 — Thiết lập công cụ, học phong cách edit, sửa loa (tổng hợp các lượt trước)
- Yêu cầu: edit video, lồng tiếng bằng giọng nhân bản, học cách edit từ kênh TikTok, sửa loa.
- Đã làm: cài uv, FFmpeg, VieNeu-TTS 3.8.7, yt-dlp (venv D:\Edit video MHY\.venv); tải 3 video mới nhất của @thuycontentthuonghieu, phân tích và ghi phong cách edit; nhân bản giọng lần 1 (4 bản A–D); cài lại driver Intel Smart Sound + Realtek/Dolby từ Windows Update, loa chạy lại.
- File tạo/sửa: D:\Edit video MHY\phong_cach_edit.md; D:\Edit video MHY\mau_tiktok\; D:\Edit video MHY\giong_toi\; D:\Edit video MHY\output\clone_test\; D:\Edit video MHY\tools\
- Còn dang dở / việc tiếp theo: nên khởi động lại máy cho driver Dolby; người dùng nghe lần 1 thấy không giống.

## 2026-12-16 — Nhân bản giọng lần 2
- Yêu cầu: giọng lần 1 không giống, làm lại.
- Đã làm: cắt thêm 3 đoạn mẫu E, F, G; nhân bản lại cả 7 đoạn A–G với denoise tắt.
- File tạo/sửa: D:\Edit video MHY\output\clone_test_v2\nhanban_mau_A..G.wav; D:\Edit video MHY\giong_toi\mau_E/F/G.wav; D:\Edit video MHY\tools\clone_test.py
- Còn dang dở / việc tiếp theo: chờ người dùng nghe và chọn. Nếu vẫn không giống: thu riêng 8 giây giọng sạch, hoặc chuyển ElevenLabs.

## 2026-12-16 — Thêm mẹo tiết kiệm token vào nếp làm việc
- Yêu cầu: đưa các mẹo tiết kiệm token vào nếp làm việc.
- Đã làm: thêm mục 6 "Tiết kiệm token" vào skill; mục ghi chú bổ sung đổi thành mục 7.
- File tạo/sửa: $HOME\.claude\skills\nep-lam-viec\SKILL.md
- Còn dang dở / việc tiếp theo: không.

## 2026-12-16 — Mẹo dùng Claude Code hiệu quả
- Yêu cầu: ngoài tiết kiệm token, còn cách nào dùng Claude Code hiệu quả.
- Đã làm: trả lời mẹo: plan mode, skill cho việc lặp lại (edit-video-mhy), giảm hỏi quyền (/fewer-permission-prompts), Esc ngắt / rewind, gửi ảnh chụp màn hình, @ nhắc file, chạy nhiều phiên song song, git để hoàn tác script, CLAUDE.md dự án, lịch tự động, nhờ Claude tự kiểm tra kết quả.
- File tạo/sửa: không (chỉ nhật ký).
- Còn dang dở / việc tiếp theo: gợi ý git init cho thư mục dự án (chỉ theo dõi script/md).

## 2026-12-16 — Tạo skill "Edit video MHY" + bước cắt thô
- Yêu cầu: đưa cách edit đã học vào skill tên "Edit video MHY"; cắt thô cảnh xấu/lỗi trước khi edit.
- Đã làm: tạo skill edit-video-mhy gồm SKILL.md, tài liệu phong cách, 3 script: roughcut.py (tự bỏ đoạn mờ/tối/cháy sáng/rung, 0,3s đầu cuối), voiceover.py (giọng VieNeu + phụ đề karaoke từ khoá vàng), render.py (dựng 1080x1920, cảnh ~2s, nhạc nền, -14 LUFS). Chạy thử cả quy trình trên video 8606308648705.mp4: cắt thô giữ 83,8/90,1s; video thử 12,8s, -14,5 LUFS, phụ đề hiển thị đúng.
- File tạo/sửa: $HOME\.claude\skills\edit-video-mhy\ (SKILL.md, references\phong_cach_edit.md, scripts\roughcut.py, voiceover.py, render.py); D:\Edit video MHY\output\test_skill\ (kich_ban.txt, roughcut\, voice.wav, subs.ass, video_thu_v1.mp4)
- Còn dang dở / việc tiếp theo: người dùng xem video thử và góp ý; chọn giọng nhân bản (lần 2 chưa phản hồi); Mẫu B (vlog) và C (feedback) chưa có script riêng.

## 2026-12-16 — Mẫu vlog bán yến chưng sẵn
- Yêu cầu: làm video dạng vlog kèm nội dung bán yến chưng sẵn.
- Đã làm: viết script vlog.py (tiêu đề Daily Vlog, chú thích mốc giờ, lời kể bán hàng + phụ đề karaoke, CTA); dựng thử 23,8s từ video 8606308648705.mp4 với giọng "Ngọc Huyền"; viết kịch bản mẫu + danh sách cảnh cần quay; cập nhật skill (Mẫu D mặc định cho shop yến).
- File tạo/sửa: D:\Edit video MHY\output\vlog_yen_thu\ (plan.json, vlog_yen_v1.mp4); D:\Edit video MHY\kich_ban_vlog_yen.md; $HOME\.claude\skills\edit-video-mhy\ (SKILL.md, scripts\vlog.py)
- Còn dang dở / việc tiếp theo: quay thêm cận cảnh hũ yến, rót yến, đóng gói; người dùng góp ý video thử; chọn giọng (nhân bản hoặc có sẵn); nhạc nền.

## 2026-12-16 — Bật git
- Yêu cầu: bật git để có thể hoàn tác script.
- Đã làm: cài Git for Windows 2.56.1 (winget); git init + commit đầu ở D:\Edit video MHY (chỉ script + .md, bỏ qua .venv, .tools, output, giong_toi, mau_tiktok, Video cần edit, file media) và ở $HOME\.claude\skills; thêm quy tắc commit sau khi sửa vào nếp làm việc.
- File tạo/sửa: D:\Edit video MHY\.gitignore; $HOME\.claude\skills\.gitignore; nep-lam-viec\SKILL.md
- Còn dang dở / việc tiếp theo: không.

## 2026-12-16 22:52 — Hỏi cách chuyển video iPhone 18 sang Windows không dây
- Yêu cầu: chuyển video từ iPhone 18 qua máy Windows nhanh, không dây, giữ nguyên dung lượng gốc.
- Đã làm: tư vấn dùng LocalSend (cùng Wi-Fi, gửi file gốc), lưu ý tắt "Tối ưu hoá dung lượng iPhone"/chọn "Tất cả dữ liệu ảnh", so dung lượng sau khi chuyển.
- File tạo/sửa: D:\Edit video MHY\nhat_ky_lam_viec.md
- Còn dang dở / việc tiếp theo: không.

## 2026-12-16 22:55 — Cài LocalSend trên máy tính
- Yêu cầu: cài LocalSend trên Windows để nhận video từ iPhone không dây.
- Đã làm: cài LocalSend 1.19.1 bằng winget (installer GitHub chính thức, đã kiểm hash), mở app.
- File tạo/sửa: $HOME\AppData\Local\Programs\LocalSend\localsend_app.exe (app); nhật ký này.
- Còn dang dở / việc tiếp theo: người dùng cài LocalSend trên iPhone, cho phép tường lửa nếu được hỏi, thử gửi và so dung lượng.

## 2026-12-16 — Edit thử 2 video (font Phudu, kịch bản kể chuyện, 45–60s)
- Yêu cầu: đổi font phụ đề sang Phudu; kịch bản kể chuyện hay, viết sau khi xem + nghe video; mỗi video 45–60s; edit thử 2 video trong "Video cần edit".
- Đã làm: tải font Phudu (Google Fonts, OFL) vào skill; đổi mọi chữ sang Phudu; thêm transcribe.py (faster-whisper small) để nghe lời nói; thêm speed/zoom cho vlog.py; sửa tô từ khoá (chỉ tô cụm đã đánh dấu, tô đủ cụm nhiều tiếng); ẩn chú thích khi hiện CTA. Dựng video1_v2 (48s) và video2_v2 (55s), -14 LUFS.
- File tạo/sửa: D:\Edit video MHY\output\edit_thu_2video\ (roughcut\, loi_noi\, plan_video1.json, plan_video2.json, video1_v2.mp4, video2_v2.mp4, kich_ban.md; bản v1 là bản lỗi tô từ khoá); skill edit-video-mhy (SKILL.md, fonts\, scripts\voiceover.py, vlog.py, render.py, transcribe.py)
- Còn dang dở / việc tiếp theo: người dùng kiểm tra kịch bản (quan hệ "bà/bé", chi tiết đơn khách); giọng vẫn là "Ngọc Huyền"; chưa có nhạc nền; Whisper medium tải bị treo nên dùng small.

## 2026-12-16 23:07 — Hỏi file nhận qua LocalSend lưu ở đâu trên iPhone
- Yêu cầu: gửi ảnh qua LocalSend rồi, trên iPhone lưu ở đâu.
- Đã làm: hướng dẫn: app Ảnh (nếu bật "Lưu vào thư viện"), nếu không thì app Tệp > Trên iPhone > LocalSend.
- File tạo/sửa: nhật ký này.
- Còn dang dở / việc tiếp theo: không.

## 2026-12-16 — Thêm nhạc nền nhẹ + hiệu ứng âm thanh, sửa lồng tiếng
- Yêu cầu: người dùng không nghe thấy lồng tiếng; thêm hiệu ứng âm thanh và nhạc nền nhẹ.
- Đã làm: kiểm tra — video v2 CÓ lồng tiếng nhưng âm thanh mono và giữa các câu im lặng hoàn toàn; chuyển xuất stereo. Tự tổng hợp bộ âm thanh (whoosh, pop, ding, nhạc piano nhẹ 70s) vào assets của skill; vlog.py trộn giọng + nhạc (tự hạ khi có lời) + SFX. Sửa lỗi ducking chạy quá chậm. Dựng video1_v3 (48s), video2_v3 (55s): lời ~-16 dB, nhạc nghỉ ~-35 dB, tổng -14 LUFS, stereo.
- File tạo/sửa: D:\Edit video MHY\output\edit_thu_2video\video1_v3.mp4, video2_v3.mp4; skill edit-video-mhy (assets\*.wav, scripts\make_audio_assets.py, scripts\vlog.py, SKILL.md)
- Còn dang dở / việc tiếp theo: người dùng nghe thử, góp ý độ to nhạc; giọng vẫn "Ngọc Huyền"; kịch bản chờ người dùng kiểm tra chi tiết.

## 2026-12-16 — Lồng tiếng liền mạch + kịch bản hài hước (v4)
- Yêu cầu: lồng tiếng nói liên tục, không ngắt dài; kịch bản giọng hài hước, storytelling.
- Đã làm: thêm chế độ "script" đọc liền mạch vào vlog.py (nghỉ 0,15s, CTA hiện từ câu cuối, báo số giây dư); viết lại 2 kịch bản hài hước 13 câu; dựng video1_v4 (48s, lời 0,3–45,2s) và video2_v4 (55,2s, lời 0,3–51,9s), stereo, -14 LUFS, không còn khoảng lặng > 0,6s trừ đoạn cuối. Dừng 2 lần dựng cũ bị chạy trùng, xoá file dở dang do mình tạo.
- File tạo/sửa: D:\Edit video MHY\output\edit_thu_2video\ (plan_video1.json, plan_video2.json, video1_v4.mp4, video2_v4.mp4, kich_ban.md); skill edit-video-mhy (scripts\vlog.py, SKILL.md)
- Còn dang dở / việc tiếp theo: người dùng xem v4, kiểm tra chi tiết kịch bản; giọng vẫn "Ngọc Huyền".

## 2026-12-16 — Chốt quy trình một lệnh trong skill Edit video MHY
- Yêu cầu: khi cách edit và lồng tiếng đã ổn định thì đưa vào skill; lần sau chỉ gọi skill + gửi video là xong.
- Đã làm: thêm scripts\prep.py (cắt thô + nghe lời + bảng khung hình, 1 lệnh, ~30s/2 video) và scripts\auto_plan.py (brief → plan: tự chọn tốc độ, thời lượng 45–60s, chia cảnh, zoom, chú thích). Viết lại SKILL.md thành quy trình 6 bước làm trọn gói, chốt cấu hình v4 (Phudu, đọc liền mạch, giọng hài hước, nhạc nhẹ, SFX). Chạy thử prep + auto_plan + vlog trên video 1: ra video 45s đúng chuẩn; chỉnh ước tính tốc độ đọc (4,0 tiếng/giây, chừa 3s cuối).
- File tạo/sửa: $HOME\.claude\skills\edit-video-mhy\ (SKILL.md, scripts\prep.py, scripts\auto_plan.py); D:\Edit video MHY\output\test_auto\ (bản chạy thử)
- Còn dang dở / việc tiếp theo: giọng mặc định vẫn "Ngọc Huyền" cho tới khi người dùng chọn giọng nhân bản.

## 2026-12-16 — Bản v5: chuyển cảnh, icon động, giọng biểu cảm, bỏ chữ giữa
- Yêu cầu: giọng giống người hơn (như ElevenLabs) có cười/thở; thêm chuyển cảnh motion graphic; icon hợp video; chỉ giữ phụ đề dưới.
- Đã làm: kiểm tra VieNeu — hỗ trợ [cười], [thở dài], [hắng giọng] + temperature; tạo 5 bản nghe thử (4 giọng + giọng nhân bản mẫu E). vlog.py: chuyển cảnh xfade 8 kiểu + whoosh, lia nhẹ mỗi cảnh, icon emoji Noto động (nảy lên, pop), thẻ biểu cảm ẩn khỏi phụ đề, mặc định bỏ chữ giữa màn hình. auto_plan: đếm tiếng bỏ emoji/thẻ. Dựng video1_v5 (50,3s) và video2_v5 (56,1s), -14,1 LUFS. Không train được giọng trên máy này (cần GPU).
- File tạo/sửa: D:\Edit video MHY\output\test_auto\ (brief_video1/2.json, plan_video1/2_v5.json, video1_v5.mp4, video2_v5.mp4); D:\Edit video MHY\output\thu_giong_bieu_cam\*.wav; skill edit-video-mhy (scripts\vlog.py, auto_plan.py, voice_test.py, assets\icons\, SKILL.md)
- Còn dang dở / việc tiếp theo: người dùng chọn giọng; quyết định có fine-tune trên Colab hay dùng ElevenLabs không.

## 2026-12-17 — Soạn bài Facebook bán yến cho trang Mộc Hương Yến - Hà Nội
- Yêu cầu: đăng status bán yến hôm nay kèm ảnh từ Desktop lên trang Facebook.
- Đã làm: chọn ảnh LỤC GIAC YEN.png (bỏ qua ảnh thương hiệu khác, giấy tờ cá nhân); viết bài giọng vui; người dùng đăng nhập; soạn bài trên trang "Mộc Hương Yến - Hà Nội" (người dùng tự chọn ảnh). Facebook chỉ cho hẹn lịch sớm nhất ~30 phút sau nên không hẹn 10:00 được. Hộp soạn bài bị đóng khi chưa đăng (hai bên cùng thao tác); kiểm tra: không có bài/lịch/nháp, không bấm nhầm gì. Người dùng chọn tự đăng; nội dung đã chép vào clipboard.
- File tạo/sửa: D:\Edit video MHY\output\facebook\status_ban_yen_20261217.md
- Còn dang dở / việc tiếp theo: người dùng tự đăng bài. Trình duyệt trong app không tải file lên được — lần sau cần người dùng chọn ảnh, hoặc dùng Claude in Chrome nếu họ đồng ý.

## 2026-12-17 — Google Maps: kiểm tra định vị + đổi tên "Yến sào Mộc Hương"
- Yêu cầu: kiểm tra địa điểm Mộc Hương Yến trên Google Maps để xe công nghệ tìm dễ; đổi tên thành "Yến sào Mộc Hương".
- Đã làm: địa điểm đã có (Số 93 xóm Trại thôn, Xuân Trạch, Đông Anh; Plus Code 3VJ4+X3; 0983 888 862; hồ sơ đã xác minh). Người dùng đăng nhập Google; đổi tên trong Hồ sơ doanh nghiệp → đang chờ Google duyệt (≤10 phút). Không tạo quảng cáo Google Ads (trang Ads bị mở nhầm, đã thoát).
- File tạo/sửa: (không có file; thay đổi trên Google Business Profile)
- Còn dang dở / việc tiếp theo: người dùng xác nhận địa chỉ/ghim (Facebook ghi Vin Global Gate Cổ Loa); hướng dẫn thêm địa điểm trên Grab/Be/Xanh SM; kiểm tra lại tên sau khi Google duyệt.
- (bổ sung 2026-12-17) Thêm dòng địa chỉ 2 "Cổng sau Trung tâm Triển lãm Quốc gia (VEC)" trong hồ sơ Google; đã lưu. Ghim giữ nguyên (cạnh Sân phía Nam – Trung tâm Triển lãm Việt Nam). Chờ người dùng xác nhận ghim có cần dời không.
- (bổ sung) Người dùng xác nhận ghim đúng. Xong việc Google Maps; còn chờ Google duyệt tên mới.

## 2026-12-17 — Đồng bộ tên "Yến sào Mộc Hương" trên các kênh
- Yêu cầu: đồng bộ tên Yến sào Mộc Hương trên Google Maps, Facebook, Zalo, TikTok, Shopee.
- Đã làm: Google Maps — tên mới đã được duyệt (hồ sơ đã xác minh). Facebook trang "Mộc Hương Yến - Hà Nội" — đã điền tên mới tới bước "Gửi đi phê duyệt", CHƯA gửi (đổi xong khoá 60 ngày, có thể báo người theo dõi) — chờ người dùng xác nhận. TikTok, Shopee Seller Centre, Zalo OA — trình duyệt chưa đăng nhập.
- File tạo/sửa: (không)
- Còn dang dở / việc tiếp theo: người dùng xác nhận gửi đổi tên Facebook; đăng nhập TikTok/Shopee/Zalo OA (Zalo dùng mã QR) để đổi tên tiếp.
- (bổ sung) Facebook: người dùng nhập mật khẩu xác nhận; trang facebook.com/mochuongyen giờ hiện tên "Yến sào Mộc Hương" (khoá đổi tên 60 ngày). Còn TikTok, Shopee, Zalo OA chờ đăng nhập.

## 2026-12-17 — Hướng dẫn Zalo OA Business
- Yêu cầu: bỏ TikTok/Shopee; hướng dẫn dùng Zalo OA Business để tiếp cận khách.
- Đã làm: soạn hướng dẫn 5 bước (hoàn thiện OA, tự động trả lời + menu, kéo khách quan tâm bằng QR/ưu đãi/link, chăm sóc bán lại + broadcast/ZNS, Zalo Ads) kèm mẫu tin chào mừng, từ khoá, lịch tuần.
- File tạo/sửa: D:\Edit video MHY\huong_dan_zalo_oa.md
- Còn dang dở / việc tiếp theo: nếu người dùng đăng nhập Zalo OA (quét QR), có thể cài giúp tin chào mừng, trả lời tự động, menu.

## 2026-12-17 — Cài Zalo Business (zBusiness) trên Zalo PC
- Yêu cầu: cài giúp Zalo Business để tiếp cận khách.
- Đã làm (qua Zalo PC, tài khoản "Mộc Hương Yến"): thêm 5 tin nhắn nhanh /gia, /diachi, /dathang, /ngoaigio, /camon (giữ /xinchao có sẵn); sửa trả lời tự động "Cả ngày – Người lạ" thành lời chào Yến sào Mộc Hương và BẬT (chỉ gửi người chưa kết bạn; mẫu nghỉ trưa gửi tất cả vẫn TẮT); thêm thẻ phân loại Đã mua, Khách VIP, Mua biếu, Chờ giao. Không đọc/gửi tin trong các cuộc trò chuyện.
- File tạo/sửa: (không; thay đổi trong Zalo)
- Còn dang dở / việc tiếp theo: Danh mục sản phẩm (cần giá, ảnh từng loại yến); gắn thẻ cho khách cũ; in QR Zalo lên tem hũ.

## 2026-12-17 — Chuẩn bị bảng giá
- Yêu cầu: làm danh mục sản phẩm Zalo; người dùng chưa có bảng giá.
- Đã làm: kiểm tra Desktop — file docx là bài viết, không có giá; poster 1.png (Mộc Hương Yến) có giá tinh chế gia đình 50g 2.000.000đ, 100g 3.950.000đ. Tạo mẫu bảng giá để điền.
- File tạo/sửa: D:\Edit video MHY\bang_gia_dien.md
- Còn dang dở / việc tiếp theo: người dùng điền giá → tạo danh mục sản phẩm Zalo + ảnh bảng giá.

## 2026-12-17 — Danh mục sản phẩm Zalo Business + cập nhật /gia
- Yêu cầu: lấy bảng giá từ ảnh gửi danh bạ "người thân" trên Zalo, tạo danh mục sản phẩm.
- Đã làm: đọc ảnh bảng giá (chỉ mở đúng ảnh đó): yến chưng tươi 70ml 70k, 100ml 100k, 120ml 150k, 200ml 200k, 12 vị; người dùng xác nhận. Tạo 6 sản phẩm trong "Danh mục của Mộc Hương Yến" (4 hũ yến chưng — ảnh hũ yến z3385444542997; tổ yến tinh chế gia đình 50g 2.000.000đ, 100g 3.950.000đ — ảnh poster 1.png). Cập nhật tin nhắn nhanh /gia kèm giá.
- File tạo/sửa: D:\Edit video MHY\bang_gia_yen_chung.md
- Còn dang dở / việc tiếp theo: có thể thiết kế ảnh bảng giá thương hiệu; chia sẻ danh mục cho khách khi chat.

## 2026-12-17 — Video tải về điện thoại bị mờ
- Yêu cầu: video thành phẩm xem trên điện thoại bị mờ.
- Đã làm: kiểm tra — video nguồn chỉ 480×854, ~1,2 Mbps (đã bị Zalo nén); video dựng 1080p 4–5 Mbps nhưng phóng từ 480p nên mờ; chuyển qua Zalo/Messenger còn nén thêm. Nâng cấu hình xuất trong vlog.py (lanczos, unsharp nhẹ, CRF 17/16, maxrate 14M); thêm bước kiểm tra độ phân giải nguồn và hướng dẫn chuyển file không nén vào SKILL.md.
- File tạo/sửa: skill edit-video-mhy (scripts\vlog.py, SKILL.md)
- Còn dang dở / việc tiếp theo: xin file video gốc (gửi dạng File/Quick Share/cáp); dựng lại bản v6 nét hơn.

## 2026-12-17 — Nhận video gốc qua LocalSend
- Đã làm: mở LocalSend trên máy tính; lần đầu chỉ nhận 5 ảnh (ảnh chụp TikTok, ảnh chụp CapCut, 2 logo mới "Yến Sào Mộc Hương", thư cảm ơn); sau đó nhận IMG_3549.MOV (1080×1920, HEVC 60fps, 11,8 Mbps, 63s). Chép vào thư mục dự án.
- File tạo/sửa: D:\Edit video MHY\Video cần edit\goc_20261217\IMG_3549.MOV (bản gốc vẫn ở Downloads)
- Còn dang dở / việc tiếp theo: edit video này bằng skill Edit video MHY khi người dùng yêu cầu.

## 2026-12-17 — Hỏi về con đường sau Triển lãm / đường liên thôn Xuân Trạch
- Yêu cầu: (có thể) xoá chú thích "cổng sau Triển lãm" trên Google Maps vì đường sau đã bị xoá; xem vệ tinh hướng con đường "trả cho dân Xuân Trạch" và đường liên thôn Xuân Trạch – Lại Đà – Đông Trù.
- Đã làm: chưa thao tác (lượt dùng 5 giờ ~94%); hỏi xác nhận việc xoá dòng địa chỉ; giải thích ảnh vệ tinh chỉ thấy hiện trạng, quy hoạch phải tra cổng quy hoạch / UBND xã.
- Còn dang dở / việc tiếp theo: sau 13:20 (phiên mới) xoá dòng "Cổng sau Trung tâm Triển lãm Quốc gia (VEC)" nếu người dùng đồng ý; xem vệ tinh + bản đồ quy hoạch khu Xuân Trạch.
- (bổ sung) Người dùng chọn GIỮ NGUYÊN dòng "Cổng sau Trung tâm Triển lãm Quốc gia (VEC)" trên Google Maps. Việc còn lại: xem vệ tinh/quy hoạch đường Xuân Trạch – Lại Đà – Đông Trù (phiên sau).
- (bổ sung) Đã hẹn tác vụ "xem-ve-tinh-duong-xuan-trach" chạy 13:25 ngày 17/12/2026 (chế độ Auto): chụp vệ tinh, tra quy hoạch, lưu báo cáo vào D:\Edit video MHY\ban_do_duong_xuan_trach\.

## 2026-12-17 13:35 — Xem vệ tinh và quy hoạch đường liên thôn Xuân Trạch (tác vụ hẹn giờ)
- Yêu cầu: xem Google Maps vệ tinh khu Xuân Trạch – VEC – Lại Đà – Đông Trù, tra quy hoạch, lập báo cáo về phương án "trả đường".
- Đã làm: chụp 4 ảnh vệ tinh và 2 ảnh bản đồ quy hoạch (quyhoach.hanoi.vn, phân khu N8/GN(A)). Xác định nghĩa trang "Bãi Cát" (3VH6+X5W) nằm giữa thôn, góc nam VEC và sông Ngũ Huyện Khê. Thấy một chỗ qua sông gần trạm bơm Lại Đà. Bản đồ quy hoạch có đường dọc hai bờ sông và một đường cắt ngang sang khu đô thị Lại Đà. Viết báo cáo, có danh sách câu hỏi gửi UBND xã và BQL dự án Vinhomes Cổ Loa.
- File tạo/sửa: D:\Edit video MHY\ban_do_duong_xuan_trach\bao_cao.md (+ 6 ảnh .jpg)
- Còn dang dở / việc tiếp theo: chưa so ảnh lịch sử (Google Earth); chưa xác nhận Bãi Cát có đúng là nghĩa trang Xuân Trạch không; chưa xem được chú giải và thông tin ô đất (cổng quy hoạch phải đăng nhập); cần ra tận nơi xem chỗ qua sông.

## 2026-12-17 14:00 — Edit video giọng thật (IMG_3549.MOV)
- Yêu cầu: edit video bằng giọng thật của người dùng, không AI; chữ chạy, âm thanh, video nét.
- Đã làm: prep (cắt thô bỏ đầu/cuối; video 1080p 60fps có lời người dùng suốt). Whisper medium lại treo → dùng small + thời gian từng chữ, tự sửa lời. Viết scripts\giongthat.py (giữ giọng gốc, lọc ồn/EQ/nén, jump-cut 13 đoạn có zoom, phụ đề karaoke \kf Phudu, icon, nhạc -24 dB, whoosh). Dựng video_giongthat_v1.mp4: 39,7s, 1080×1920, ~10 Mbps, -15 LUFS. Cập nhật SKILL.md (chế độ giọng thật), transcribe.py lưu json từng chữ.
- File tạo/sửa: D:\Edit video MHY\output\20261217_giongthat\ (plan_giongthat.json, video_giongthat_v1.mp4, loi_phu_de.md); skill: scripts\giongthat.py, scripts\transcribe.py, SKILL.md
- Còn dang dở / việc tiếp theo: người dùng kiểm tra lời phụ đề (9 dòng ⚠️ là đoán) → dựng lại v2.
- (bổ sung) Người dùng xác nhận lời phụ đề video_giongthat_v1 là ĐÚNG — bản v1 là bản chốt.

## 2026-12-17 — Kịch bản quay lại video yến thô (tạo trải nghiệm + niềm tin)
- Yêu cầu: video giọng thật chưa hấp dẫn; cần nội dung khiến khách thích trải nghiệm yến thô và tin sản phẩm.
- Đã làm: soạn kịch bản 10 câu (hook câu hỏi giá thô vs tinh chế, mở thùng, nguồn gốc, soi tổ, nói thật tổ già/xấu, ngâm thử nở bung, kéo sợi, trải nghiệm tự nhặt, hỗ trợ nhặt/chưng, CTA) kèm cảnh quay từng câu, lời liền mạch để tập, mẹo quay/thu giọng.
- File tạo/sửa: D:\Edit video MHY\kich_ban_yen_tho_trai_nghiem.md
- Còn dang dở / việc tiếp theo: người dùng quay theo kịch bản, gửi qua LocalSend → dựng bằng giongthat.py.

## 2026-12-17 — Lồng tiếng giọng nhân bản từ video gốc rõ nét
- Yêu cầu: lồng tiếng kịch bản trải nghiệm yến thô bằng giọng giống nhất của người dùng.
- Đã làm: cắt 4 mẫu giọng sạch (mau_goc1..4) từ IMG_3549 (lọc ồn, chuẩn âm); tạo 4 bản nghe thử; viết 11 câu kịch bản khớp cảnh đã quay (bỏ cảnh ngâm/kéo sợi chưa quay); dựng video_longtieng_v1.mp4 52s bằng mẫu goc2 (temperature 0.8), zoom vào tay/tổ yến để giảm lộ khẩu hình, -14 LUFS. Sửa vlog.py: lời dài hơn cảnh thì tự kéo dài cảnh cuối.
- File tạo/sửa: D:\Edit video MHY\giong_toi\mau_goc1..4.wav; D:\Edit video MHY\output\20261217_longtieng\ (brief.json, plan.json, video_longtieng_v1.mp4, nghe_thu\*.wav); skill scripts\vlog.py
- Còn dang dở / việc tiếp theo: người dùng chọn mẫu giọng giống nhất (goc1–4) → dựng lại nếu khác goc2; vài cảnh vẫn thấy miệng.
- (bổ sung) Người dùng: không bản giọng nhân bản nào (goc1–4) giống. Kết luận: VieNeu nhân bản tức thì không đạt; đề xuất người dùng tự thu đọc kịch bản (giọng thật) hoặc ElevenLabs.
- (bổ sung) Tư vấn: ElevenLabs cũng là giọng AI; khuyên người dùng nói thật trước camera theo dàn ý (hoặc tự thu voice-over), dựng bằng giongthat.py.

## 2026-12-17 14:13 — Gửi video giọng thật v1 sang iPhone qua LocalSend
- Đã làm: gửi video_giongthat_v1.mp4 (52 MB) từ máy tính "[máy tính]" sang iPhone "[iPhone]" bằng LocalSend — lần 1 lỗi (app iPhone chạy ngầm), lần 2 thành công (Finished/Done). Lỡ mở trùng 2 bản LocalSend → đã tắt và mở lại 1 bản.
- Lưu ý lần sau: iPhone phải mở LocalSend ở tab Nhận, màn hình sáng; trên máy tính chỉ mở 1 bản LocalSend.

## 2026-12-17 — Caption đăng bài cho video giọng thật v1
- Đã làm: viết caption TikTok/Reels, Facebook, Zalo + hashtag + mẹo giờ đăng, bám nội dung video (yến thô Nha Trang – Khánh Hoà, nói thật tổ già/xấu, thợ nhặt giúp, inbox tư vấn).
- File tạo/sửa: D:\Edit video MHY\output\20261217_giongthat\caption_dang_bai.md

## 2026-12-17 — Phân tích đối thủ Yến Chưng Nóng – Ngọc Nga + kịch bản thu âm
- Yêu cầu: xem kênh TikTok đối thủ, phân tích, viết kịch bản để thu âm theo văn phong đó.
- Đã làm: lấy danh sách ~70 video, tải 3 video nhiều view nhất (13,7K / 7,0K / 2,2K), nghe lời (không có lời nói — chỉ nhạc/âm thanh gốc), xem khung hình 1 giây/khung, lấy mô tả. Viết phân tích 6 điểm + 3 kịch bản 15–20s (giờ cao điểm, đơn khủng, hộp quà Tết) kèm cảnh quay, caption mẫu, mẹo quay. Không chép lời đối thủ.
- File tạo/sửa: D:\Edit video MHY\phan_tich_doi_thu_ngocnga.md; video mẫu D:\Edit video MHY\mau_tiktok\ngocnga\ (chỉ để học)
- Còn dang dở / việc tiếp theo: người dùng chọn kịch bản, quay cảnh + thu giọng, gửi qua LocalSend → dựng.

## 2026-12-17 — Chốt hướng làm content: hình thật, giọng thật, AI làm hậu trường
- Người dùng: video AI không chân thật, tự quay thì không biết làm sao cho thật; cần niềm tin khách, hình thật, nội dung hay, tiết kiệm thời gian, đăng nhiều nền tảng.
- Đề xuất: bạn chỉ quay thật (10–15 phút/ngày theo danh sách gợi ý nói), mình lo phần còn lại (chọn cảnh, sắp câu chuyện, cắt, phụ đề, caption từng nền tảng, lịch đăng, mẫu trả lời khách). Chờ người dùng đồng ý để lập bộ khung.

## 2026-12-17 — Lập bộ khung content (hình thật, giọng thật)
- Đã làm: bo_khung_content.md gồm quy trình hằng ngày của người dùng (10–15 phút) và việc Claude làm; 5 chủ đề xoay vòng; lịch + 14 thẻ gợi ý quay 18–31/12/2026 (Noel, quà Tết); đồ quay; mẫu trả lời khách (giá dùng /gia, ship để trống điền số thật). Gắn hướng đã chốt + lệnh "Edit video MHY hôm nay" vào SKILL.md.
- File tạo/sửa: D:\Edit video MHY\bo_khung_content.md; $HOME\.claude\skills\edit-video-mhy\SKILL.md
- Còn dang dở / việc tiếp theo: người dùng điền phí ship/ưu đãi/giá hộp quà; quay theo thẻ từ 18/12.

- (bổ sung) Người dùng: trả lời dài quá khó đọc → từ nay trả lời 3–5 dòng, đã lưu memory.

## 2026-12-17 — Kết nối Canva
- Đã hiện nút kết nối Canva (connector); thử Claude in Chrome nhưng tiện ích chưa kết nối/chưa đăng nhập. Chờ người dùng cài/đăng nhập tiện ích hoặc bấm Connect Canva.

## 2026-12-17 — Kiểm tra UltraViewer
- UltraViewer 6.06 + dịch vụ đang chạy, có mạng, đang nối 2 máy chủ UltraViewer (cổng 443), tường lửa không chặn. Máy khởi động lại 16/12 21:23 → mật khẩu UltraViewer có thể đã đổi. Có 2 tiến trình UltraViewer_Desktop. Người dùng không cho mở cửa sổ UltraViewer.

## 2026-12-18 — Chuẩn bị đẩy lên GitHub (đổi máy)
- Đã cài GitHub CLI (gh); kiểm tra 2 kho Git (D:\Edit video MHY và $HOME\.claude\skills), không có khoá bí mật; commit sạch. Người dùng chưa có tài khoản GitHub → chờ tạo tài khoản rồi chạy: gh auth login, tạo 2 kho riêng tư, push. Đã tắt cửa sổ Terminal đăng nhập.

## 2026-12-18 — Đẩy lên GitHub
- Tài khoản buithikimlan9287-hue. Tạo 2 kho RIÊNG TƯ và push: edit-video-mhy-du-an (D:\Edit video MHY) và edit-video-mhy-skills ($HOME\.claude\skills). Thêm cai_dat_may_moi.md (cách tải về máy mới). Không đưa video/ảnh/giọng lên.

## 2026-12-18 — Thêm quy tắc push GitHub vào nếp làm việc
- Skill nep-lam-viec mục 3: xong mỗi tác vụ phải commit + push cả 2 kho riêng tư (du-an, skills).

## 2026-12-18 — Công khai 2 kho GitHub
- Theo yêu cầu người dùng: che thông tin cá nhân (tên máy, tên Wi-Fi, ID trang/quảng cáo, tên danh bạ, tên người dùng Windows → $HOME), gộp lịch sử thành 1 commit sạch, đẩy đè, rồi chuyển 2 kho edit-video-mhy-du-an và edit-video-mhy-skills sang CÔNG KHAI. Quy tắc nep-lam-viec đã cập nhật: kho công khai → không ghi thông tin riêng tư vào file theo dõi.

## 2026-12-18 — Prompt tiếp tục dự án trên máy mới (Windows + Mac)
- Viết prompt_tiep_tuc_du_an.md (2 prompt dán vào Claude), viết lại cai_dat_may_moi.md (mục Windows, Mac, chung); sửa prep.py chạy được trên Mac (font Phudu đi kèm, HF_HOME chỉ đặt trên Windows); thêm 'trả lời ngắn' vào nep-lam-viec.

## 2026-12-18 — Kịch bản kể chuyện người nhà làm yến cùng
- Người dùng kể một câu chuyện cá nhân để làm video kể chuyện bằng giọng nhân bản (ElevenLabs thử 1 video). Đã viết lại kịch bản ngắn ~45s có hook + câu hỏi cuối (lưu local trong output/, không đưa lên GitHub). Chờ người dùng duyệt kịch bản và quyết định thu giọng cho ElevenLabs.

## 2026-12-20 — Edit video chị gửi (yến chưng xếp khay)
- Yêu cầu: edit video .mov chị gửi (phiên landing page) thành video dọc TikTok có phụ đề.
- Đã làm: prep (cắt thô bỏ 0,6s đầu + 0,3s cuối); video không có lời → không lồng giọng AI, dựng bằng giongthat.py: 12 câu phụ đề chữ chạy hài kiểu storytelling + icon + nhạc nhẹ + tiếng gốc. Đo -16,2 LUFS, khung hình kiểm tra ổn.
- File tạo: output\20261220_video_chi_gui\yen_chung_xep_khay_phude_v1.mp4, kich_ban.md, plan_giongthat.json
- Còn dang dở: nguồn chỉ 720p ~2 Mbps (hơi mờ) → xin file gốc qua LocalSend; chị kiểm tra 2 dòng ⚠️ trong kich_ban.md (táo đỏ, thoại khách).

## 2026-12-20 — Video yến chưng xếp khay bản v2 (logo + nhạc beat)
- Yêu cầu: chữ chạy theo hành động, từ gợi vị giác; nhạc/hiệu ứng viral; cuối video chèn logo.
- Đã làm: viết lại 12 câu phụ đề; tự tạo nhạc beat 118 BPM + riser; màn kết 4s nền be kem với logo đỏ gốc + liên hệ; ghép bằng ffmpeg (xfade), -14,9 LUFS.
- File tạo: output\20261220_video_chi_gui\yen_chung_xep_khay_logo_v2.mp4, kich_ban_v2.md, plan_v2.json, man_ket_logo.png, nhac_beat_viral.wav
- Còn dang dở: chị duyệt; xác nhận táo đỏ / hạt sen; chị muốn gửi file gốc qua chat (không cần LocalSend).

## 2026-12-20 — Chị xác nhận chi tiết video v2
- Chị xác nhận đúng táo đỏ + hạt sen; đã bỏ dấu ⚠️ trong kich_ban_v2.md và cập nhật HANDOVER.


## 2026-12-20 — Bỏ yêu cầu LocalSend
- Chị dặn: không bắt gửi qua LocalSend nữa, chị gửi thẳng vào chat. Đã sửa skill edit-video-mhy + memory.


## 2026-12-20 — Thử cách gửi video nét
- Video Zalo và IMG_3891.mp4 vẫn 720p (đã bị nén sẵn). Chị quay mới IMG_3929.MOV, gửi qua Tệp → nhận nguyên 1080p HEVC 10 Mbps. Đã ghi cách gửi vào skill + memory.


## 2026-12-20 — Gửi video bình thường cũng nét
- IMG_3611.mov gửi bình thường vẫn 1080p 12 Mbps → chat không nén. Đã sửa skill + memory.


## 2026-12-20 — Edit IMG_3611 (tổ yến tinh chế) phong cách chuyên nghiệp
- Yêu cầu: edit chuyên nghiệp, không nhiều icon (chị chê trẻ con).
- Đã làm: video 1080p không lời 18s → 5 câu chữ ngắn không icon, nhạc piano nhẹ, màn kết logo 4s; -14,6 LUFS.
- File: output\20261220_IMG_3611\to_yen_tinh_che_chuyen_nghiep_v1.mp4, kich_ban.md, plan.json
- Còn: chị xác nhận 'tinh chế'. Đã lưu memory: ít icon.


## 2026-12-20 — Chị xác nhận IMG_3611 là yến tinh chế
- Không cần sửa video.


## 2026-12-20 — Edit IMG_2285 (ăn thử trước, chia túi yến)
- Yêu cầu: edit video IMG_2285.mp4, làm tiêu đề theo kiểu kênh @thuycontentthuonghieu.
- Đã làm: cắt thô, 12 câu phụ đề không icon, tiêu đề 3,5s đầu "Ăn thử trước / rồi mới chia cho khách" (Cambria đậm + Cambria nghiêng vàng; Georgia nghiêng lỗi dấu tiếng Việt), màn kết logo 4s, nhạc nhẹ, -14,1 LUFS, 48s.
- Nguồn 720p 2,4 Mbps (đã nén sẵn) → báo chị gửi bản .MOV gốc nếu còn.
- File: output\20261220_IMG_2285\an_thu_truoc_chia_tui_yen_v1.mp4, kich_ban.md, plan.json
- Còn: chờ chị xác nhận trong túi là yến tươi làm sạch sẵn.

## 2026-12-20 — IMG_2285 bản v2 (bỏ 2s đầu, tiêu đề kiểu kênh mẫu)
- Yêu cầu: cắt đoạn đầu không có người; tiêu đề giống kênh @thuycontentthuonghieu (chữ đậm to + dòng viết tay).
- Đã làm: bỏ 2s đầu (plan_v2.json); tiêu đề "NẾM TRƯỚC" Phudu 900 vàng kem + "rồi mới bán cho khách" Dancing Script; 46s, -14,2 LUFS.
- Font viết tay có sẵn trên Windows (Gabriola, Segoe Script) thiếu dấu tiếng Việt → chị đồng ý tải Dancing Script (Google Fonts, OFL) vào skill fonts\DancingScript-VF.ttf.
- File: output\20261220_IMG_2285\nem_truoc_chia_tui_yen_tieu_de_v2.mp4
