# SLP HANDBACK EXAMPLES & DISPOSITIONS
> Tài liệu tham chiếu các mẫu Handback chuẩn cho Peer theo 4 loại Disposition

---

## 1. Bốn loại Disposition

| Disposition | Khi nào sử dụng? |
| :--- | :--- |
| **`CONFIRM`** | Toàn bộ nhiệm vụ hoàn tất, tất cả phép kiểm tra pass, không phát sinh rủi ro chặn. |
| **`PARTIAL`** | Hoàn thành phần lớn nhưng còn một số biên chưa kiểm chứng được hết hoặc cần review thêm. |
| **`CHALLENGE`** | Phát hiện giả định ban đầu của Lead bị sai, hoặc giải pháp hiện tại sẽ gây lỗi nghiêm trọng. |
| **`BLOCKED`** | Thiếu prerequisite, thiếu quyền hạn, phát hiện dependency mới hoặc môi trường lỗi. |

---

## 2. Mẫu Handback Thực tế (Ví dụ Task 001 - Scout Architecture)

```markdown
# HANDBACK 001 — CarPlay iOS Architecture Baseline

**Disposition:** CONFIRM

## Scope actually handled
- Đọc và phân tích `spec/PDR-carplay-ios.md`
- Khảo sát các yêu cầu CarPlay SceneDelegate và CPTemplateApplicationScene

## Changes or findings
- Xác định CarPlay yêu cầu `CPTemplateApplicationSceneDelegate` riêng biệt với `UIWindowSceneDelegate` của iPhone.
- Audio Engine cần cấu hình `AVAudioSessionCategoryPlayback` với option `.mixWithOthers` khi chạy NowPlaying.
- Bản đồ dẫn đường cần khai báo entitlement `com.apple.developer.carplay-maps`.

## Verification and exact results
- Đối chiếu 100% các yêu cầu Phase 1 trong PDR với Apple CarPlay HIG 2026.
- Đã xác nhận template MapTemplate hỗ trợ đầy đủ các nút bấm POI và Search Intent.

## Residual risks / Unknowns
- [HIGH] Cần Human xác nhận Apple Developer Account đã được Apple phê duyệt CarPlay Entitlement hay chưa.
- [MEDIUM] Cần kiểm tra độ trễ khi kết nối CarPlay không dây (Wireless CarPlay).

## Incidental discoveries
- PDR có đề cập đến Vehicle Data (Phase 2) nhưng chưa nêu rõ hãng xe hỗ trợ OBD-II hay CarPlay native telemetry.

## Terminal sentinel
- `TASK_COMPLETE`
```
