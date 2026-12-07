## 1. Project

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
   - Mặc định: data/rooms_sample.csv (30 phòng giả lập R01–R30)
   - Hoặc Upload trên web: data/rooms_real_thuduc.csv (20 tin thật Thủ Đức T01–T20)
         │
         v
  [2. Kiểm tra dữ liệu — data.py]
   - Kiểm tra đủ 8 cột bắt buộc, không trùng ID, không thiếu chữ,
     giá > 0, diện tích > 0, khoảng cách >= 0, điểm security/amenities là số nguyên 1–5.
         │
         v
  [3. Lọc ngân sách cứng — app.py]
   - Chỉ giữ các phòng có monthly_cost_vnd <= Budget.
   - Nếu 0 phòng: báo tăng ngân sách.
   - Nếu 1 phòng: báo chỉ có 1 lựa chọn để tham khảo.
         │
         v
  [4. Thuật toán TOPSIS — topsis.py]
   - Chuẩn hóa 5 trọng số người dùng (tổng = 1.0; nếu cả 5 = 0 thì báo lỗi hợp lệ).
   - Bước 1: Lập ma trận quyết định X.
   - Bước 2: Chuẩn hóa vector R = x_ij / sqrt(sum(x_kj^2)).
   - Bước 3: Nhân trọng số V = r_ij * w_j.
   - Bước 4: Xác định phương án lý tưởng tốt nhất (A+) và tệ nhất (A-).
   - Bước 5: Tính khoảng cách Euclidean D+ (tới A+) và D- (tới A-).
   - Bước 6: Tính điểm C_i = D- / (D+ + D-) trong [0, 1] rồi sắp xếp giảm dần.
         │
         v
  [5. Giao diện hiển thị & Xuất dữ liệu — ui/preferences.py & ui/results.py]
   - Sidebar: Upload CSV, chỉnh Budget, 4 nút Preset Profiles, 5 thanh trượt trọng số.
   - Main View:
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

## 3. Tien do hien tai (Code & Evidence Pack)

| File đã có sẵn | Nội dung bên trong | 
| :--- | :--- | 
| [docs/report/ch1-problem-statement-and-scope.md](ch1-problem-statement-and-scope.md) | Chương 1 (đã viết, còn 1 `TODO` cần thêm trích dẫn) | 
| [docs/report/ch2-theoretical-background.md](ch2-theoretical-background.md) | Chương 2 (nền tảng lý thuyết DSS & TOPSIS) | 
| [docs/report/ch3-requirements-and-rubric.md](ch3-requirements-and-rubric.md) | Chương 3 (đã cập nhật `FR-15`, `FR-16` sang `Implemented`) | 
| [docs/data-validation.md](data-validation.md) | Báo cáo kiểm định 30 phòng `rooms_sample.csv` | 
| [docs/topsis-worked-example.md](topsis-worked-example.md) | **Toàn bộ ma trận tính tay 3 phòng** (`R01`, `R02`, `R03`) với $X, R, V, A^+, A^-, D^+, D^-, C_i$ | 
| [docs/sensitivity-results.md](sensitivity-results.md) | **Bảng kết quả độ nhạy** (4 Preset Profiles, 3 mức ngân sách 3M/4M/5M, và 4 cặp *dominated rooms*) | 
| [docs/architecture-notes.md](architecture-notes.md) | **Kiến trúc 3 tầng, DFD, mô tả module & tính năng** | 
| [docs/test-evidence.md](test-evidence.md) | **Log 23/23 test PASS** và bảng ánh xạ từng test tới `FR/NFR` | 

---

## 4. how to run app

```powershell
git pull origin main
.\.venv\Scripts\python.exe -m streamlit run app.py
```

*(Nếu máy chưa tạo `.venv`, chạy `py -3 -m venv .venv` rồi `.\.venv\Scripts\python.exe -m pip install -e .` trước).*

