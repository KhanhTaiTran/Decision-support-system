# Kế Hoạch Dự Án 

**TOPIC:** Student Housing Decision Support System  
**Cập nhật:** 07/12/2026 · **Seminar Day:** 11/12/2026

---

## 1. Phân chia Task theo Mức độ Ưu tiên (Priority Tiers)

```text
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 1: CORE ESSENTIALS (Solo Coder: Trần Khánh Tài)                  │
│ • 4 Preset Profiles (Đã xong) • Upload/Export CSV (FR-15, FR-16)       │
│ • UI Top 3 Highlight Cards    • Ví dụ tính tay 3 phòng (NFR-04)        │
│ • Test tự động 100% (NFR-05)  • Evidence Pack cho team viết báo cáo    │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │ (Xong trước Code Freeze 09/12)
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 2: VISUAL ANALYTICS (Offline-Safe)                               │
│ • Biểu đồ Altair so sánh điểm TOPSIS (C_i) & đa tiêu chí cho Top 3     │
│ • Web Scraping & Live Map/Geocoding API: Chuyển sang Ch.7 Future Work  │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 3: FINAL DELIVERY (An, Phát, Trung chủ trì Report & Slides)      │
│ • Final Report PDF (25–35 trang, 8 chương, dùng số liệu & ảnh thật)    │
│ • Master Slide Deck (18–20 slides, căn đúng 20 phút cho 4 người)       │
│ • Video demo backup 3–5 phút (Tài) & Live Demo (Trung)                 │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Chi tiết Phân công Thành viên (Cơ cấu Mới)

### 2.1. Trần Khánh Tài — Solo Coder, System Integration & Evidence Pack
- **Phạm vi Code & Test (100%):**
  - Hoàn thiện Upload CSV tùy chỉnh (`FR-15`) và Export CSV kết quả xếp hạng (`FR-16`) trong `data.py`, `app.py`, `ui/results.py`.
  - Thiết kế lại Top-3 phòng dạng **Highlight Cards** kèm huy hiệu ưu điểm + thêm **Visual Analytics** (biểu đồ Altair offline).
  - Tạo bài toán đối chứng 3 phòng (`docs/topsis-worked-example.md`) và bảng kết quả phân tích độ nhạy (`docs/sensitivity-results.md`).
  - Hoàn thiện 100% unit test & `AppTest` UI (`tests/test_data.py`, `tests/test_topsis.py`, `tests/test_ui.py`), chạy `unittest` & `compileall` PASS 100%.
- **Bàn giao cho Team Report (Code Freeze tối 09/12):**
  - `docs/topsis-worked-example.md`, `docs/sensitivity-results.md`, `docs/test-evidence.md`, `docs/architecture-notes.md`, và `docs/screenshots/`.
- **Sản phẩm cuối & Thuyết trình (10–12/12):**
  - Quay video demo backup 3–5 phút (1080p, offline).
  - Trình bày Phần 3 Slide: *System Architecture & Implementation* (~5 phút, ~3 slides).

### 2.2. Hồ Ngọc An — Report Lead & Presenter Phần 1
- **Báo cáo:**
  - Hoàn thiện `TODO` ở Chương 1 (`docs/report/ch1-problem-statement-and-scope.md`) với 1–2 số liệu trích dẫn thực tế quanh ĐHQG-HCM.
  - Cập nhật trạng thái `FR-15`, `FR-16` và bảng Traceability trong Chương 3 (`docs/report/ch3-requirements-and-rubric.md`) sau Code Freeze.
  - Tổng biên tập, ghép nối Chương 1–8 thành file **Final Report PDF (25–35 trang)** thống nhất format, mục lục, và trích dẫn.
- **Thuyết trình:** Phần 1 (~4 phút, ~3 slides) — Problem Statement, Objectives, Requirements, Data & Scoring Rubric.

### 2.3. Châu Thành Phát — Math & Methodology Writer (Chương 4) & Presenter Phần 2
- **Báo cáo:**
  - Dùng số liệu & ma trận đã kiểm chứng trong `docs/topsis-worked-example.md` và `docs/sensitivity-results.md` để viết trọn vẹn **Chương 4 (TOPSIS Mathematical Modeling & Worked Example)**.
  - Diễn giải công thức chuẩn hóa vector, $A^+/A^-$, $D^+/D^-$, $C_i$ và lý do thứ hạng thay đổi khi đổi trọng số.
- **Thuyết trình:** Phần 2 (~6 phút, ~4 slides) — TOPSIS Methodology & 3-Room Worked Example + phụ trách Q&A toán học.

### 2.4. Trần Việt Trung — Evaluation/Conclusion Writer (Chương 6–8), Slide Lead & Live Demo
- **Báo cáo:**
  - Dùng `docs/test-evidence.md` và `docs/sensitivity-results.md` viết **Chương 6 (Testing & Sensitivity Analysis)**, **Chương 7 (Limitations & Future Work — gồm Web Scraping & Interactive Maps)**, và **Chương 8 (Conclusion)**.
- **Slide & Demo:**
  - Dựng **Master Slide Deck (18–20 slides, tiếng Anh)** từ nội dung của cả 4 thành viên và ảnh chụp từ `docs/screenshots/`.
  - Tập dượt và thực hiện **Live Demo 3–5 phút** trực tiếp trong buổi seminar.
- **Thuyết trình:** Phần 4 (~5 phút, ~3 slides + Live Demo 3–5 phút) — Testing, Sensitivity, Limitations & Conclusion.

---

## 3. Lộ trình Mốc Thời gian (07/12 – 12/12/2026)

| Thời điểm | Mốc công việc | Người phụ trách |
| :--- | :--- | :--- |
| **07/12 – 08/12** | Sync `origin/main`, implement Upload/Export CSV (`FR-15`, `FR-16`), Top-3 Highlight Cards, Visual Analytics (Altair), xuất `topsis-worked-example.md` & `sensitivity-results.md` | Trần Khánh Tài |
| **09/12 (22:00)** | Hoàn thiện 100% test biên & đối chứng (`NFR-04`, `NFR-05`), **CODE FREEZE**, bàn giao Evidence Pack (`test-evidence.md`, `architecture-notes.md`, `screenshots/`) | Trần Khánh Tài |
| **10/12** | Viết xong Ch.4 (Phát), Ch.6–8 (Trung), cập nhật Ch.1 & Ch.3 (An); quay video backup & test cài đặt máy thứ 2 (Tài) | Cả nhóm |
| **11/12** | Ghép **Final Report PDF (25–35 trang)** & chốt **Master Slide Deck (18–20 slides)**; tổng duyệt 20 phút + Demo + Q&A | Cả nhóm (An chủ trì PDF, Trung chủ trì Slide) |
| **12/12** | **SEMINAR DAY** — Báo cáo, Live Demo & Q&A | Cả nhóm |

---

## 4. Quy ước Lập trình & Kiểm tra Trước khi Commit

* **Ngôn ngữ 100% Tiếng Anh** cho code, giao diện, commit, tài liệu báo cáo và slide (giữ nguyên tên thành viên).
* **Schema Contract:** Không đổi tên 5 cột cốt lõi: `monthly_cost_vnd`, `distance_km`, `area_m2`, `security_score`, `amenities_score`.
* **Kiểm tra bắt buộc:**
  ```powershell
  .\.venv\Scripts\python.exe -m unittest discover -s tests -v
  .\.venv\Scripts\python.exe -m compileall -q app.py src tests
  ```
