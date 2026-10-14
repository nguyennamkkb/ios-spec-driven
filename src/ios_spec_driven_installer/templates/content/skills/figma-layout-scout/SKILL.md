---
name: figma-layout-scout
description: Scout Figma nodes against code and user intent into figma-scout docs
---

# Figma Layout Scout

Scout 1+ node Figma, đối chiếu code hiện tại + ý định user, đúc kết vào `agent-docs/figma-scout/<slug>/`. Chỉ đọc + ghi docs, không sửa code app.

## Input

- 1+ link Figma dạng `.../design/<fileKey>/...?node-id=NNNNN-MMMMM`.
- Slug yêu cầu (<5 từ) + ý định user (muốn áp cái gì, giữ cái gì).

## Procedure

1. Parse link: `fileKey` + `nodeId` (`17405-106467` → `17405:106467`).
2. Đọc tool docs `xd://mcp__figma_get_figma_data` trước lần gọi đầu, rồi fetch từng node (mỗi node 1 call, batch song song).
3. Trích từng node: tên + W×H + cây layer (loại/tên/node ID/số đo) + text verbatim + màu/token + vị trí (y, padding, gap). Mọi số đo kèm node ID; không đọc được thì ghi "chưa xác định", không đoán.
4. Đọc code đối chiếu (file liên quan, dùng `grep`/`read` vùng cần thiết). Mỗi nhận xét khớp/lệch kèm `file:line` + giá trị code.
5. Ghi `agent-docs/figma-scout/<slug>/`:
   - `README.md`: nguồn, node, màn đối chiếu, ý định user, bảng verdict (thiết kế × code × kết luận) + mục mức sẵn sàng làm nguồn chân lý.
   - `<node>.md` mỗi node: spec gọn + đối chiếu code + delta + điểm hỏi designer + sơ đồ mermaid liên kết element + mục bố cục nút (trái/phải/trên/dưới, gap).
6. Deltas quyết định theo ý định user (áp/giữ/bỏ), không tự thiết kế thêm.

## Rules

- Không sửa file source app; chỉ tạo file trong `agent-docs/figma-scout/`.
- Verbatim text Figma; phân biệt text thật vs placeholder.
- Không có MCP Figma/quyền đọc → DỪNG, báo BLOCKED verbatim, không bịa spec.
