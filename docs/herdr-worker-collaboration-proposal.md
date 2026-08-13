# Đề xuất: Worker-to-worker collaboration cho Herdr

**Trạng thái:** Draft để review — chưa sửa bất kỳ skill nào.

## Quyết định đề xuất

Không dùng một cơ chế duy nhất cho mọi trao đổi.

| Tình huống | Kênh | Ai điều phối | Artifact bắt buộc |
|---|---|---|---|
| Làm rõ nhỏ, không đổi kết quả | Direct message A → B | Worker gửi tự chịu trách nhiệm | Không; worker owner ghi lại nếu thông tin được dùng |
| Kết luận ảnh hưởng thiết kế, scope, hoặc cần evidence | Consultation request/answer | Main tạo và theo dõi | Có: request + answer |
| Phần việc độc lập cần thực hiện | Child task request/answer | Chỉ main giao và ưu tiên | Có: request + answer |

`Direct message` chỉ là kênh vận chuyển nhanh. Answer/request và deliverable cuối mới là nguồn sự thật.

## Luồng an toàn

```text
Main giao Task A cho owner (`worker-a`)
                 |
                 | cần một fact nhỏ, không quyết định
                 +--> direct message tới `worker-b` --> trả lời --> `worker-a` tiếp tục
                 |
                 | cần review / evidence / việc con
                 +--> consultation request tới main
                          |
                          +--> main giao Task B cho `worker-b`
                                  |
                                  +--> answer có evidence
                          |
                 +--> main gửi đường dẫn answer cho `worker-a`
                 +--> `worker-a` tích hợp, chịu trách nhiệm Task A
```

## Quy tắc bắt buộc

1. **Main là scheduler duy nhất.** Worker không tự giao execution task, không đổi ưu tiên của worker khác, và không tự đánh dấu state của worker khác.
2. **Owner không thay đổi.** `worker-a` vẫn chịu trách nhiệm Task A sau khi tham vấn `worker-b`; `worker-b` chỉ chịu trách nhiệm deliverable Task B.
3. **Single writer.** Mỗi worker chỉ cập nhật `herdr-context/<self>/_state/status.json` của chính mình; mọi cập nhật dùng temp-file + atomic rename.
4. **Không vòng chờ.** Consultation ghi rõ deadline/điều kiện tiếp tục. Nếu B cũng cần A, B báo main thay vì ping ngược A.
5. **Không dùng message làm evidence.** Khi câu trả lời ảnh hưởng output, B phải trả lời trong answer artifact hoặc A phải ghi rõ fact, nguồn, thời điểm vào answer cuối.
6. **Không sửa cùng một file song song** trừ khi main chia phạm vi file rõ ràng hoặc dùng worktree riêng.

## Khi nào worker tự trao đổi với worker khác?

Worker chỉ tự chủ về **chọn kênh trao đổi**, không tự chủ về **tạo/cấp phát công việc**.

- Khi đã có role registry và collaboration protocol trong context, worker tự gửi direct message cho một worker phù hợp nếu chỉ cần làm rõ low-impact fact.
- Worker không cần hỏi main lại cho từng câu hỏi nhỏ.
- Nếu chưa biết role, thấy conflict, cần evidence quyết định, hoặc câu trả lời có thể làm task đổi scope: worker không tự ping ngang; gửi consultation request cho main.
- Main tạo consultation/child task, chọn worker nhận việc, và thông báo đường dẫn answer về owner task.

## Bootstrap context từ main

Main cần nhắc **một lần khi khởi động worker** và đặt contract này vào mỗi request template ở dạng ngắn. Không cần gửi full roster trong mọi prompt.

Prompt bootstrap tối thiểu:

```text
You are worker=<worker-id>. Your assigned role is <role>; confidence=<level>.
Read `herdr-context/_registry/workers.json` and the collaboration protocol before work.
You may direct-message another worker only for low-impact factual clarification.
For an evidence-bearing decision, scope change, or subtask, send a consultation request to main.
Never assign work, alter another worker's state, or edit overlapping files without main's scope.
```

Khi main giao từng task, request chỉ cần thêm `owner`, `task_kind`, phạm vi, cùng reference tới registry/protocol version. Worker tự đọc registry hiện hành để biết worker nào có role gì; main chỉ phải gửi role roster đầy đủ lại khi registry đổi hoặc worker không còn context.

## Các skill cần thay đổi

| Skill | Thay đổi cần thiết | Lý do |
|---|---|---|
| **Mới: `herdr-collaborate`** | Định nghĩa triage: direct message vs consultation vs child task; message envelope; escalation; anti-deadlock. | Đây là hành vi ngang mới; tách riêng để không làm `herdr-worker` thành một workflow quá dài. |
| `herdr-worker` | Ở đầu task, nêu owner task; thêm “khi cần trợ giúp” gọi `herdr-collaborate`; cấm tự delegate execution task; yêu cầu đưa consultation evidence vào answer cuối. | Worker hiện chỉ biết request của mình và chỉ notify `main`. |
| `herdr-delegate` | Bổ sung metadata `parent_task`, `task_kind` (`primary`, `consultation`, `child`), `owner`, và route theo capability registry. Main là actor duy nhất tạo child/consultation request. | Hiện skill chọn theo user-name hoặc idle status; chưa có chuyên môn và parent-child trace. |
| **Mới: `herdr-roster`** | Quản lý registry năng lực bất biến theo phiên: role, strengths, exclusions, evidence, confidence, availability. | Roster hiện chỉ lưu type/tier/status/pane; không thể route theo năng lực một cách có cơ sở. |
| `herdr-state` | Chỉ bổ sung nếu cần trace durable: `active_consultations[]` hoặc `waiting_on[]`. Không dùng state để chứa hội thoại. | State hiện đã đủ cho lifecycle cơ bản; mở schema chỉ khi cần polling dependency. |
| `herdr-compact` | Tùy chọn: tóm tắt consultation còn mở và capability profile reference. | Hữu ích cho handoff; không phải điều kiện để chạy version đầu. |

## Capability registry đề xuất

Đặt riêng, ví dụ `herdr-context/_registry/workers.json`; không trộn với `status.json` vì capability là thông tin routing chung, còn state là runtime per-worker. Key là `worker_id` động; role không suy ra từ tên worker.

```json
{
  "schema_version": 1,
  "workers": {
    "<worker-id>": {
      "role": "ux_ui_specialist",
      "strengths": ["native iOS UI review", "information hierarchy", "accessibility"],
      "avoid_without_review": ["security", "data migration", "purchase logic"],
      "confidence": "provisional",
      "evidence": []
    }
  }
}
```

Main là authority duy nhất gán và thay đổi role lâu dài cho worker. Main có thể gán `ux_ui_specialist` ở mức **provisional** ban đầu, calibration bằng vài task thiết kế có rubric, rồi tăng hoặc hạ confidence dựa trên evidence — không dựa vào tên worker, model, hoặc pane label.

## Direct-message contract đề xuất

Chỉ gửi một câu hỏi có thể trả lời ngắn:

```text
[FYI | QUESTION] task=<owner-task-id>
Need: <một câu hỏi cụ thể>
Impact if wrong: <none | low>
Reply: <fact + file:path:line nếu có>
```

Không dùng direct message nếu `Impact if wrong` là medium/high, nếu cần sửa file, hoặc nếu cần lựa chọn trade-off. Khi đó worker gửi cho main một consultation request với question, context, required evidence, deadline và ảnh hưởng lên task owner.

## Kế hoạch triển khai sau khi được duyệt

1. Tạo `herdr-collaborate` và `herdr-roster` với contract trên.
2. Sửa `herdr-worker` và `herdr-delegate` để gọi hai skill mới và mang metadata parent/owner.
3. Chỉ mở rộng schema `herdr-state` nếu cần chờ consultation qua nhiều phiên; nếu không, giữ schema v1.
4. Viết 3 scenario test bằng Markdown: hỏi fact nhanh, design consultation với worker có role UX/UI, và dependency có nguy cơ deadlock.
5. Calibration worker được gán role bằng các task read-only trước; không routing auto theo expertise trước khi có evidence.

## Tiêu chí chấp nhận

- Main vẫn biết mọi task/subtask đang tồn tại và owner của từng output.
- Một trao đổi quan trọng luôn truy ngược được về request/answer/source evidence.
- Không có worker nào ghi state của worker khác hoặc tự đổi ưu tiên.
- Một dependency bị kẹt không tạo ping-pong; nó quay về main để resolve.
- Routing nêu rõ vì sao worker được chọn và mức confidence của capability đó.
