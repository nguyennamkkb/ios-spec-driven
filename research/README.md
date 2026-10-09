# Corpus Research UI/UX Mobile

Tài liệu nền re-audit cho thiết kế UI/UX di động: chuẩn accessibility, sinh lý ngón cái, vùng chạm, mô hình nhận thức, sách kinh điển + hiện đại, thảo luận cộng đồng.

## Phương pháp

- Đọc bằng trình duyệt thật (kimi-webbridge, daemon `http://127.0.0.1:10086`).
- Task #008 dùng đúng MỘT group `slp-research`; trước khi bắt đầu `list_tabs` trả về `[]` (0 tab). A1–E14 materialize từ handback #004, E15–E21/F2 từ handback #007 — không re-browse, không mở thêm group nào (0 group đã dùng trong task này).
- Mỗi khẳng định truy được về handback #004 (A–E14, F1) hoặc #007 (E15–E21, F2). Field không xác minh được giữ UNKNOWN, không suy diễn.
- Thứ bậc nguồn: A (chuẩn/vendor/peer-reviewed) > B > C > D. Không trích AI output.

## Index

| # | Cụm | Nguồn | Tác giả/NXB | Ngày/phiên bản | URL | File | Nhãn |
|---|---|---|---|---|---|---|---|
| A1 | A | WCAG 2.2 | W3C AG WG | Rec 12 Dec 2024 | https://www.w3.org/TR/WCAG22/ | sources/001-wcag-2-2.md | FACT |
| A2 | A | Understanding WCAG 2.2 | W3C WAI | Updated 11 Feb 2025 | https://www.w3.org/WAI/WCAG22/Understanding/ | sources/002-understanding-wcag-2-2.md | FACT |
| A3 | A | SC 2.5.8 Target Size (Minimum) | W3C | WCAG 2.2 | https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html | sources/003-target-size-minimum.md | FACT |
| A4 | A | SC 2.5.5 Target Size (Enhanced) | W3C | WCAG 2.2 | https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html | sources/004-target-size-enhanced.md | FACT |
| A5 | A | Apple HIG — Layout | Apple | 9 Sep 2026 | https://developer.apple.com/design/human-interface-guidelines/layout | sources/005-apple-hig-layout.md | FACT |
| A6 | A | Apple HIG — Accessibility | Apple | 2026 | https://developer.apple.com/design/human-interface-guidelines/accessibility | sources/006-apple-hig-accessibility.md | FACT |
| A7 | A | Material accessible design / usability | Google | M2 archived + M3 current | https://m2.material.io/design/usability/accessibility.html | sources/007-material-accessible-design.md | FACT |
| B1 | B | How Do Users Really Hold Mobile Devices? | Steven Hoober / UXmatters | 18 Feb 2013 | https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php | sources/008-hoober-how-users-hold.md | FACT |
| B2 | B | Design for Fingers, Touch, and People, Part 1 | Steven Hoober / UXmatters | 6 Mar 2017 | https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php | sources/009-hoober-design-for-fingers.md | FACT |
| B3 | B | Touch Targets on Touchscreens | Aurora Harley / NN/g | 5 May 2019 | https://www.nngroup.com/articles/touch-target-size/ | sources/010-nng-touch-target-size.md | FACT |
| B4 | B | The Thumb Zone | Samantha Ingram / Smashing | 19 Sep 2016 | https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users/ | sources/011-thumb-zone-smashing.md | FACT |
| C1 | C | Apple HIG — Buttons (44pt) | Apple | 2026 | https://developer.apple.com/design/human-interface-guidelines/buttons | sources/012-apple-hit-target-44pt.md | FACT |
| C2 | C | Material touch target 48dp | Google | M2 archived | https://m2.material.io/design/usability/accessibility.html | sources/013-material-48dp-touch-target.md | FACT |
| C3 | C | Guidelines for touch targets | Microsoft Learn | 27 Sep 2026 | https://learn.microsoft.com/en-us/windows/apps/develop/input/guidelines-for-targeting | sources/014-microsoft-touch-targeting.md | FACT |
| C4 | C | Accessible Target Sizes Cheatsheet | Vitaly Friedman / Smashing | 27 Apr 2023 | https://www.smashingmagazine.com/2023/04/accessible-tap-target-sizes-rage-taps-clicks/ | sources/015-tap-target-cheatsheet-hoober.md | FACT |
| D1 | D | Laws of UX (site) | Jon Yablonski | 2026 | https://lawsofux.com/ | sources/016-laws-of-ux.md | FACT |
| D2 | D | Minimize Cognitive Load | Kathryn Whitenton / NN/g | 22 Dec 2013 | https://www.nngroup.com/articles/minimize-cognitive-load/ | sources/017-nng-minimize-cognitive-load.md | FACT |
| D3 | D | Progressive Disclosure | Jakob Nielsen / NN/g | 3 Dec 2006 | https://www.nngroup.com/articles/progressive-disclosure/ | sources/018-nng-progressive-disclosure.md | FACT |
| D4 | D | Miller 1956 + Cowan 2001 | Miller / Cowan | 1956 / 2001 | https://psycnet.apa.org/record/1957-02914-001 | sources/019-miller-cowan-working-memory.md | FACT |
| D5 | D | Sweller 1988 CLT | John Sweller / Wiley | Apr 1988 | https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog1202_4 | sources/020-sweller-cognitive-load-theory.md | FACT |
| D6 | D | Gestalt Similarity | Aurora Harley / NN/g | 6 Sep 2020 | https://www.nngroup.com/articles/gestalt-similarity/ | sources/021-nng-gestalt-similarity.md | FACT |
| E1 | E | The Design of Everyday Things | Don Norman / Basic Books | Rev. 2013 | Google Books | sources/022-norman-design-everyday-things.md | FACT |
| E2 | E | Don't Make Me Think, Revisited | Steve Krug / New Riders | 3rd 2013 | Google Books | sources/023-krug-dont-make-me-think.md | FACT |
| E3 | E | About Face | Cooper et al. / Wiley | 3rd 2007, 4th 2014 | Google Books | sources/024-cooper-about-face.md | FACT |
| E4 | E | Designing the User Interface | Shneiderman / Addison-Wesley | 3rd 1998, 4th 2004 | Google Books | sources/025-shneiderman-designing-ui.md | FACT |
| E5 | E | Mobile First | Wroblewski / A Book Apart | 2011 | https://abookapart.com/products/mobile-first | sources/026-wroblewski-mobile-first.md | FACT |
| E6 | E | Designing Mobile Interfaces | Hoober & Berkman / O'Reilly | 2011 | Google Books | sources/027-hoober-berkman-mobile-interfaces.md | FACT |
| E7 | E | Tapworthy + Designing for Touch | Josh Clark | 2010 / 2015 | Google Books | sources/028-clark-tapworthy-touch.md | FACT |
| E8 | E | Designing with the Mind in Mind | Jeff Johnson | 2013 | Google Books | sources/029-johnson-mind-in-mind.md | FACT |
| E9 | E | 100 Things Every Designer... | Weinschenk | 2011 | Google Books | sources/030-weinschenk-100-things.md | FACT |
| E10 | E | Designing Interfaces | Tidwell / O'Reilly | 2006 / 2010 | Google Books | sources/031-tidwell-designing-interfaces.md | FACT |
| E11 | E | Usability Engineering | Nielsen / Morgan Kaufmann | 1993 | https://www.nngroup.com/books/usability-engineering/ | sources/032-nielsen-usability-engineering.md | FACT |
| E12 | E | Essential Mobile Interaction Design | Banga & Weinhold / Addison-Wesley | 2014 | Google Books | sources/033-banga-essential-mobile-ixd.md | FACT |
| E13 | E | Refactoring UI | Wathan & Schoger (tự XB) | 2019 | Google Books | sources/034-refactoring-ui.md | FACT |
| E14 | E | Practical UI | Dannaway (tự XB) | UNKNOWN | https://www.adhamdannaway.com/ui-design-book | sources/035-dannaway-practical-ui.md | FACT |
| E15 | E | Hooked | Eyal + Hoover / Portfolio | 2014 | Google Books | sources/036-eyal-hooked.md | FACT |
| E16 | E | Designing Multi-Device Experiences | Levin / O'Reilly | 2014 | Google Books | sources/037-levin-multi-device.md | FACT |
| E17 | E | The Mobile Frontier | Hinman / Rosenfeld | Jun 2012 | Google Books | sources/038-hinman-mobile-frontier.md | FACT |
| E18 | E | Mobile Design Pattern Gallery | Neil / O'Reilly | 2012 / 2014 | Google Books | sources/039-neil-pattern-gallery.md | FACT |
| E19 | E | Articulating Design Decisions | Greever / O'Reilly | 2nd 2020 | Google Books | sources/040-greever-design-decisions.md | FACT |
| E20 | E | Universal Principles of Design | Lidwell et al. / Rockport | 2010 / 2023 | Google Books | sources/041-lidwell-universal-principles.md | FACT |
| E21 | E | Laws of UX (book, 2nd ed.) | Yablonski / O'Reilly | 2024 | Google Books | sources/042-yablonski-laws-of-ux-book.md | FACT |
| F1 | F | Optimum button size (UX.SE #39023) | Cộng đồng UX.SE | 57k views | https://ux.stackexchange.com/questions/39023/what-is-the-optimum-button-size-of-touch-screen-applications | sources/043-uxse-touch-button-size.md | ANECDOTAL |
| F2 | F | Comically big phones (HN #28874387) | Cộng đồng HN | 15 Oct 2021 | https://news.ycombinator.com/item?id=28874387 | sources/044-hn-big-phones-thumb.md | ANECDOTAL |

## Cách dùng

- Thiết kế màn hình mới: đọc `topics/05-touch-target-size.md` (ngưỡng) + `topics/04-thumb-physiology-reach.md` (vùng đặt) trước.
- Review flow: `topics/03-wcag-2.2-accessibility.md` (checklist) + `topics/06-cognitive-psychology-models.md` (giảm tải).
- Chọn sách đọc sâu: `topics/01-books-classic.md` và `topics/02-books-modern.md`.
- Mọi con số trích dẫn phải kèm nguồn file; mục `## Unknown` trong từng file không được suy diễn thêm.

## Bảng ngưỡng then chốt

| Ngưỡng | Giá trị | Nguồn |
|---|---|---|
| Sàn tuyệt đối (AA) | 24x24 CSS px | 003 |
| Mục tiêu CTA (AAA) | 44x44 CSS px | 004 |
| iOS hit region | 44x44 pt (visionOS 60x60) | 012 |
| Android touch target | 48x48 dp ≈ 9mm, spacing 8dp | 007/013 |
| Microsoft | 7.5mm (40px @135ppi) | 014 |
| NN/g | 1cm x 1cm | 010 |
| Theo vị trí (Hoober) | đỉnh 11mm, đáy 12mm, giữa ≥7mm | 015 |
| Contrast | 4.5:1 (≤17pt) / 3:1 (≥18pt, bold) | 006 |
| Dynamic Type | 200% (watchOS 140%) | 006 |
| Working memory | ~4 chunks | 019 |
| Tương tác | <400ms (Doherty) | 016 |
| Cầm máy | 49% một tay / 36% cradle / 15% hai tay; 75% bằng ngón cái | 008/011 |
| Bottom tabs | tối đa 5 | 011/015 |
