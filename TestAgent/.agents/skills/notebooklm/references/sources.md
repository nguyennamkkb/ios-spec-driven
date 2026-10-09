# Sources — chi tiết

Nguồn chính: https://support.google.com/notebooklm/answer/16215270?hl=en

## Loại hỗ trợ
- Audio: 3g2, 3gp, aac, aif/aiff, amr, au, avi, cda, m4a, mid, mp3, mp4, mpeg, ogg, opus, ra/ram, snd, wav, wma. File được transcribe lúc import, chỉ giữ text. Không hỗ trợ audio không có lời. Audio kém chất lượng dễ fail.
- Text paste, Google Docs, Google Slides (≤100 slides), Google Sheets (~100k tokens), ảnh (avif/bmp/gif/heic/heif/ico/jp2/jpe/jpeg/jpg/png/tif/tiff/webp — một số ảnh kém hiệu quả), DOCX/TXT/MD/PDF/CSV/PPTX, EPUB, Play Books đủ điều kiện (chỉ text), Web URL, YouTube public có caption, Gemini Chats.
- Mỗi source ≤500.000 từ hoặc ≤200MB. Mỗi notebook ≤50 sources (Free).

## Import Drive
- Cần quyền view trở lên. Auto-sync mỗi vài phút; có thể sync tay bằng "Click to sync with Google Drive".
- Mất quyền / file bị xóa → source inaccessible: chat và Studio bỏ qua, nhưng vẫn tính vào limit 50.
- Không xóa/sửa file gốc trong Drive. Không import footnote/comment. Nhiều tab Docs/Sheets gộp thành 1 source.

## Web URL
- Chỉ scrape text HTML. Bỏ ảnh, video nhúng, trang lồng nhau. Paywall không hỗ trợ. PDF qua URL tính như PDF source.

## YouTube URL
- Chỉ public + có caption (tự up hoặc auto) + có lời nói. Chỉ lấy transcript.
- Video <72h tuổi có thể chưa import được. Không giới hạn độ dài trừ khi caption >500.000 từ.
- Video bị xóa/private → source tự xóa trong 30 ngày.
- Lỗi thường gặp: link sai, video unsafe, thiếu caption, ngôn ngữ chưa hỗ trợ.

## Fast Research vs Deep Research
- Fast Research: gõ query → chọn Web hoặc Drive → View để xem title + mô tả liên quan + link → tick chọn → import.
- Deep Research: bật toggle Web + Deep Research → agentic duyệt hàng trăm web, vài phút mới xong → import toàn bộ hoặc chọn lọc. Chỉ 18+. Tính vào source limit; quá limit thì import một phần.
- Query mẫu: "Butterfly Anatomy", "Docs about Q4 planning", "Slides from Claire".

## Label & categorize
- Từ 5+ sources: tự động gắn label theo topic. Sửa tay: add/rename/delete label, kéo source sang label khác.

## Summarize source
- 2 cách: hỏi trong chat (nêu tên source để hẹp phạm vi), hoặc mở source viewer bên trái → Source Guide có summary tự động cả source.
