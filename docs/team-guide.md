# Hướng Dẫn Toàn Tập Cho Nhóm: Hiểu Project & Quy Trình Làm Report + Presentation

**Dự án:** Student Housing Decision Support System (Môn Information Systems Management – IU, VNU-HCM)  
**Cập nhật:** 08/12/2026 · **Ngày bảo vệ (Seminar Day):** 12/12/2026  
**Mục tiêu file này:** Giúp **Hồ Ngọc An, Châu Thành Phát, Trần Việt Trung** hiểu toàn bộ hệ thống từ A–Z **mà không cần đọc code Python**, đồng thời biết rõ từng bước mình cần làm để hoàn thành **Report PDF (25–35 trang)** và **Slide thuyết trình (18–20 slides, 20 phút)**.

---

## 1. Hiểu Nhanh Về Project Trong 2 Phút

### 1.1. Bài toán & Mục tiêu
Sinh viên gần khu vực ĐH Quốc Tế (ĐHQG-HCM) muốn chọn phòng trọ nhưng các tiêu chí thường **mâu thuẫn nhau**: phòng rẻ thì xa trường hoặc nhỏ, phòng gần trường và tiện nghi thì đắt.  
Hệ thống của nhóm là một **Model-driven Decision Support System (DSS)** giúp sinh viên:
1. **Lọc cứng theo ngân sách:** Loại bỏ ngay các phòng vượt quá số tiền tối đa sinh viên có thể trả hàng tháng.
2. **Xếp hạng đa tiêu chí bằng thuật toán TOPSIS:** Cân bằng 5 tiêu chí theo mức độ ưu tiên riêng của từng sinh viên.
3. **Giải thích minh bạch kết quả:** Không chỉ đưa ra Top 3, hệ thống còn hiện rõ điểm tương đồng $C_i$, khoảng cách tới phương án lý tưởng ($D^+$, $D^-$), biểu đồ so sánh, và cho phép đổi trọng số để xem thứ hạng thay đổi tức thì (*Sensitivity / What-if Analysis*).

### 1.2. 5 Tiêu Chí Đánh Giá Cốt Lõi
| Cột dữ liệu | Ý nghĩa | Đơn vị | Hướng tối ưu |
| :--- | :--- | :--- | :--- |
| `monthly_cost_vnd` | Tổng chi phí cố định hàng tháng | VND | **Cost** (Càng thấp càng tốt) |
| `distance_km` | Khoảng cách tới ĐH Quốc Tế (VNU-HCM) | km | **Cost** (Càng thấp càng tốt) |
| `area_m2` | Diện tích sử dụng | m² | **Benefit** (Càng cao càng tốt) |
| `security_score` | Điểm an ninh (1–5 theo rubric 4 điều kiện) | 1–5 | **Benefit** (Càng cao càng tốt) |
| `amenities_score` | Điểm tiện nghi (1–5 theo rubric 4 điều kiện) | 1–5 | **Benefit** (Càng cao càng tốt) |

---

## 2. Kiến Trúc Hệ Thống & Luồng Hoạt Động (Everything About How It Works)

```text
  [1. Dữ liệu CSV]
   • Mặc định: data/rooms_sample.csv (30 phòng giả lập R01–R30)
   • Hoặc Upload trên web: data/rooms_real_thuduc.csv (20 tin thật Thủ Đức T01–T20)
         │
         ▼
  [2. Kiểm tra dữ liệu — data.py]
   • Kiểm tra đủ 8 cột bắt buộc, không trùng ID, không thiếu chữ,
     giá > 0, diện tích > 0, khoảng cách >= 0, điểm security/amenities là số nguyên 1–5.
         │
         ▼
  [3. Lọc ngân sách cứng — app.py]
   • Chỉ giữ các phòng có monthly_cost_vnd <= Budget.
   • Nếu 0 phòng: báo tăng ngân sách (không crash).
   • Nếu 1 phòng: báo chỉ có 1 lựa chọn để tham khảo.
         │
         ▼
  [4. Thuật toán TOPSIS — topsis.py]
   • Chuẩn hóa 5 trọng số người dùng (tổng = 1.0; nếu cả 5 = 0 thì báo lỗi hợp lệ).
   • Bước 1: Lập ma trận quyết định X.
   • Bước 2: Chuẩn hóa vector R = x_ij / sqrt(sum(x_kj^2)).
   • Bước 3: Nhân trọng số V = r_ij * w_j.
   • Bước 4: Xác định phương án lý tưởng tốt nhất (A+) và tệ nhất (A-).
   • Bước 5: Tính khoảng cách Euclidean D+ (tới A+) và D- (tới A-).
   • Bước 6: Tính điểm C_i = D- / (D+ + D-) trong [0, 1] rồi sắp xếp giảm dần.
         │
         ▼
  [5. Giao diện hiển thị & Xuất dữ liệu — ui/preferences.py & ui/results.py]
   • Sidebar: Upload CSV, chỉnh Budget, 4 nút Preset Profiles, 5 thanh trượt trọng số.
   • Main View:
     - 3 thẻ Top-3 Highlight Cards (kèm badge Top Match / Lowest Cost / Closest / Largest Area).
     - Bảng Top 3 & nút Download ranked CSV (xuất toàn bộ xếp hạng + D+, D-, C_i).
     - Biểu đồ Visual Analytics (Altair offline): thanh điểm TOPSIS & so sánh đa tiêu chí Top 3.
     - Mục mở rộng: All results & Calculation details (trọng số %, D+, D-, C_i).
```

### 2.1. Hai Bộ Dữ Liệu Có Sẵn Trong `data/`
1. **`data/rooms_sample.csv` (30 phòng giả lập `R01`–`R30`, `source = synthetic`):**
   - Dùng làm **bộ dữ liệu chuẩn mặc định** để khớp 100% với Chương 3, Chương 4 (ví dụ 3 phòng `R01`, `R02`, `R03`), Chương 6 (độ nhạy & 4 cặp *dominated rooms*) và 23 automated tests.
2. **`data/rooms_real_thuduc.csv` (20 tin thật `T01`–`T20`, `source = phongtro123`):**
   - Thu thập ngày 07/12/2026 từ các tin đăng công khai tại TP. Thủ Đức (kèm `address`, `source_url`, `collected_date`, không chứa SĐT/thông tin cá nhân).
   - Dùng để **demo tính năng Upload CSV tùy chỉnh (`FR-15`)** và chứng minh hệ thống hoạt động tốt với dữ liệu thị trường thực tế (khi upload file này, giao diện tự động hiện thêm cột **Address**).

---

## 3. Hiện Trạng Tài Nguyên Đã Có (Code & Evidence Pack)

Phần **lập trình và kiểm thử (Trần Khánh Tài)** đã hoàn thành toàn bộ và kiểm tra pass **23/23 tests** (`1.416s`). Nhóm chỉ cần đọc các file tài liệu sau đây trong thư mục `docs/` để viết báo cáo và làm slide:

| File đã có sẵn | Nội dung bên trong | Ai dùng? |
| :--- | :--- | :--- |
| [docs/report/ch1-problem-statement-and-scope.md](ch1-problem-statement-and-scope.md) | Chương 1 (đã viết, còn 1 `TODO` cần thêm trích dẫn) | **An** hoàn thiện |
| [docs/report/ch2-theoretical-background.md](ch2-theoretical-background.md) | Chương 2 (nền tảng lý thuyết DSS & TOPSIS) | **An** rà soát |
| [docs/report/ch3-requirements-and-rubric.md](ch3-requirements-and-rubric.md) | Chương 3 (đã cập nhật `FR-15`, `FR-16` sang `Implemented`) | **An** rà soát |
| [docs/data-validation.md](data-validation.md) | Báo cáo kiểm định 30 phòng `rooms_sample.csv` | **An** tham chiếu |
| [docs/topsis-worked-example.md](topsis-worked-example.md) | **Toàn bộ ma trận tính tay 3 phòng** (`R01`, `R02`, `R03`) với $X, R, V, A^+, A^-, D^+, D^-, C_i$ khớp code 100% | **Phát** viết Chương 4 |
| [docs/sensitivity-results.md](sensitivity-results.md) | **Bảng kết quả độ nhạy** (4 Preset Profiles, 3 mức ngân sách 3M/4M/5M, và 4 cặp *dominated rooms*) | **Phát** (Ch.4) & **Trung** (Ch.6) |
| [docs/architecture-notes.md](architecture-notes.md) | **Kiến trúc 3 tầng, DFD, mô tả module & tính năng** | **Tài / An / Trung** dùng cho Chương 5 |
| [docs/test-evidence.md](test-evidence.md) | **Log 23/23 test PASS** và bảng ánh xạ từng test tới `FR/NFR` | **Trung** viết Chương 6 |

---

## 4. Hướng Dẫn Tự Chạy App Trên Máy Cá Nhân (Để Chụp Ảnh & Tập Demo)

Mỗi thành viên có thể tự mở app trên máy để xem giao diện thực tế, chụp ảnh chèn vào Report/Slide và tập demo:

```powershell
git pull origin main
.\.venv\Scripts\python.exe -m streamlit run app.py
```

*(Nếu máy chưa tạo `.venv`, chạy `py -3 -m venv .venv` rồi `.\.venv\Scripts\python.exe -m pip install -e .` trước).*

---

## 5. Nhiệm Vụ Cụ Thể Của Từng Thành Viên (08/12 → 12/12/2026)

### 5.1. Hồ Ngọc An — Report Lead & Presenter Phần 1 (4 phút)
**Việc cần làm:**
1. **Hoàn thiện Chương 1:** Mở `docs/report/ch1-problem-statement-and-scope.md`, tìm dòng `<!-- TODO: add one or two cited figures... -->` và bổ sung 1–2 số liệu thực tế có nguồn trích dẫn (ví dụ quy mô sinh viên ĐHQG-HCM hoặc giá phòng trọ khu vực Thủ Đức – Dĩ An từ báo chí/thông báo chính thức; tuyệt đối không dùng số liệu của `rooms_sample.csv` để nói về giá thị trường).
2. **Rà soát Chương 2 & Chương 3:** Kiểm tra danh mục tài liệu tham khảo (APA/IEEE) và thống nhất thuật ngữ tiếng Anh.
3. **Biên tập Final Report PDF (25–35 trang):** Gom toàn bộ Chương 1–8, tạo trang bìa (tên đề tài, tên 4 thành viên, MSSV, giảng viên hướng dẫn), mục lục, đánh số bảng/hình (`Table 3.1`, `Figure 5.1`...), xuất file PDF hoàn chỉnh vào tối **11/12**.
4. **Soạn & thuyết trình Phần 1 Slide (~3 slides, 4 phút):** Problem Statement, Objectives, User Stories/Requirements, Data & Scoring Rubric 1–5.

---

### 5.2. Châu Thành Phát — Math/Methodology Writer (Chương 4) & Presenter Phần 2 (6 phút)
**Việc cần làm:**
1. **Viết Chương 4 (`docs/report/ch4-topsis-modeling.md`):**
   - Dùng toàn bộ bảng số liệu trong **`docs/topsis-worked-example.md`** để trình bày bài toán tính tay 3 phòng (`R01`, `R02`, `R03`) với bộ trọng số $w = [0.35, 0.25, 0.15, 0.15, 0.10]$.
   - Giải thích rõ: vì sao cần chuẩn hóa vector (khử đơn vị VND, km, m²), vì sao Cost chọn min làm $A^+$ còn Benefit chọn max làm $A^+$, và ý nghĩa của $C_i \in [0, 1]$.
   - Thêm phần nhận xét ngắn từ **`docs/sensitivity-results.md`** (ví dụ: khi đổi từ *Balanced* sang *Budget-First*, phòng rẻ `R20` vươn lên #1 thay `R03`; khi nâng ngân sách từ 4M lên 5M, `R07` vào danh sách làm `C` của `R03` dịch nhẹ từ `0.7654` → `0.7653` do hiện tượng tương đối của TOPSIS).
2. **Soạn & thuyết trình Phần 2 Slide (~4 slides, 6 phút):** Công thức 6 bước TOPSIS + tóm tắt bảng tính tay 3 phòng chứng minh code tính đúng 100%.
3. **Chuẩn bị Q&A Toán học:** Sẵn sàng trả lời câu hỏi về *Rank Reversal* (tại sao thêm/bớt phòng làm đổi điểm), *Full Compensation*, và *Vector Normalization*.

---

### 5.3. Trần Việt Trung — Evaluation/Conclusion Writer (Chương 6–8), Slide Lead & Live Demo (5 phút + Demo 3–5 phút)
**Việc cần làm:**
1. **Viết Chương 6 (`docs/report/ch6-testing-and-sensitivity.md`):**
   - Dùng **`docs/test-evidence.md`** để trình bày chiến lược kiểm thử (23/23 automated tests: data validation, mathematical benchmark `NFR-04`, UI `AppTest` edge cases `NFR-05`, dominated rooms).
   - Dùng **`docs/sensitivity-results.md`** để trình bày 3 kịch bản phân tích độ nhạy (thay đổi Preset Profile, thay đổi Budget 3M/4M/5M, và kiểm chứng 4 cặp *dominated rooms*).
2. **Viết Chương 7 & Chương 8:**
   - **Chương 7 (Limitations & Future Work):** Nêu các giới hạn hiện tại (dữ liệu mẫu giả lập 30 phòng + bộ 20 tin thật thu thập tĩnh; đánh giá an ninh/tiện nghi phụ thuộc thông tin mô tả công khai; chỉ lọc cứng ngân sách) và hướng phát triển (**tự động hóa Web Scraping định kỳ**, **tích hợp bản đồ tương tác Folium/OpenStreetMap**, **AHP kết hợp TOPSIS** để hỗ trợ gán trọng số).
   - **Chương 8 (Conclusion):** Tóm tắt kết quả đạt được so với mục tiêu ở Chương 1.
3. **Dựng Master Slide Deck (18–20 slides, tiếng Anh):**
   - Gom slide của cả 4 người vào 1 template thống nhất, chèn ảnh chụp màn hình từ app và các biểu đồ.
4. **Tập dượt & điều khiển Live Demo (3–5 phút) ngày 12/12:**
   - **Kịch bản demo chuẩn (không cần Wi-Fi):**
     1. Mở app mặc định (`rooms_sample.csv`, Budget = `4,000,000 VND`, `Balanced`) → chỉ Top-3 cards & biểu đồ.
     2. Bấm chuyển sang `Budget-First` → thấy `R20` lên #1; bấm `Campus-Proximity` → thấy `R03` lên #1 (`0.9351`).
     3. Mở *Calculation method and current weights* để giảng viên thấy $D^+, D^-, C_i$.
     4. Test ca biên: nhập Budget = `0` (báo không có phòng, app không crash) rồi chỉnh lại `4,000,000`.
     5. Bấm **Upload custom rooms CSV** → nạp `data/rooms_real_thuduc.csv` → thấy 20 phòng thật Thủ Đức kèm cột **Address** → bấm **Download ranked CSV**.

---

### 5.4. Trần Khánh Tài — Solo Coder, Chương 5, Video Backup & Presenter Phần 3 (5 phút)
**Việc cần làm còn lại:**
1. Push code lên GitHub (`git push origin main`).
2. Chạy app chụp bộ ảnh màn hình sắc nét lưu vào `docs/screenshots/` (giao diện chính, Top-3 cards, biểu đồ Altair, Calculation Details, Upload CSV thật có cột Address).
3. Hỗ trợ ghép **Chương 5 (System Architecture & Implementation)** từ `docs/architecture-notes.md` + ảnh chụp màn hình.
4. Quay **video demo backup 3–5 phút** (1080p) phòng trường hợp trục trặc kỹ thuật lúc chiếu trực tiếp.
5. Trình bày **Phần 3 Slide (~3 slides, 5 phút):** Kiến trúc 3 tầng, luồng dữ liệu, giao diện & tính năng Upload/Export CSV.

---

## 6. Mốc Deadline Cuối Cùng (08/12 – 12/12/2026)

- **08/12:** Tài push code + chụp `docs/screenshots/`. An, Phát, Trung kéo repo mới nhất (`git pull origin main`) và bắt đầu viết Chương 4, 5, 6, 7, 8.
- **10/12 (22:00):** Hoàn tất toàn bộ bản nháp các chương + Tài quay xong video demo backup + test chạy thử app trên máy của Trung/An.
- **11/12:**
  - *Ban ngày:* An ghép hoàn chỉnh **Final Report PDF (25–35 trang)**; cả nhóm kiểm tra khớp số liệu 100% giữa Code ↔ Chương 4 ↔ Chương 6 ↔ Slide.
  - *Buổi tối:* Trung chốt **Master Slide Deck (18–20 slides)**; cả nhóm tổng duyệt bấm giờ đúng **20 phút Presentation + 4 phút Demo** và tập trả lời Q&A.
- **12/12 (SEMINAR DAY):** Có mặt sớm 15 phút, bật sẵn `streamlit run app.py` trên máy chính và máy dự phòng trước khi bảo vệ.
