
# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng             | Dữ liệu nhập (kiểu)                                         | Kết quả in ra khi hợp lệ                                                                                                                                 | Thông báo trong các bẫy                                                                                                                                                                       |
| ----------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem lô voucher      | str ép sang int                                                | Nhánh 1: danh sách đánh số 1..n kèm dòng Tổng: <n></n> voucher, giá trị <tổng>k<br /><br />Nhánh 2: danh sách k voucher mới nhất             | Lô trống: "Lô voucher đang trống."<br /><br />Nhập sai menu phụ: "Lựa chọn không hợp lệ."<br /><br />Nhập k sai (chữ, <= 0): "Lỗi: số voucher phải là số nguyên dương"      |
| 2. Phát thêm voucher  | Chuỗi mã voucher (str)                                        | "Đã phát {MÃ} trị giá {giá trị}k. Lô có {n} voucher." (cho phép thêm cả khi mã trùng)                                                         | Sai định dạng mã:<br />"Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ"<br /><br />Sai giá trị: "Lỗi: giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)" |
| 3. Kiểm tra mã trùng | Chọn giải pháp 1 (vét cạn) hoặc 2 (hash table/dict) (str) | Có trùng: "Mã trùng: {mã} ({k} lần), ..." (sắp xếp tăng dần theo mã)<br /><br />Không trùng/lô rỗng/lô 1 phần tử: "Không có mã trùng." | Nhập sai menu phụ: "Lựa chọn không hợp lệ."                                                                                                                                                |
| 4. Đo hiệu năng      |                                                                 | Bảng kết quả                                                                                                                                              | giải pháp 1ms                                                                                                                                                                                   |

## 2. Luồng chương trình

1. Khởi tạo: gọi make_voucher() để nạp lô dữ liệu mẫu ban đầu gồm 7 voucher vào bộ nhớ phụ
2. Vòng lặp chính (while true):
   - Hiển thị menu 5 lựa chọn
   - Đọc lựa chọn bằng input().strip(). Nếu ngoài 1 - 5 -> in thông báo lỗi và quay lại đầu vòng lặp (không đúng int trực tiếp để tránh crash ValueError).
   - Với mỗi chức năng 1 - 3, gọi các hàm nghiệp vụ tương ứng từ voucher.py, dùng try...except để bắt ngoại lệ và in lỗi
3. Kết thúc: Khi người dùng nhập 5, in "Đã khóa lô voucher. Tạm biệt!" và thoát vòng lặp

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1:

Duyệt từng phần tử `i` trong danh sách; nếu mã tại `i` chưa được xử lý thì duyệt lại toàn bộ danh sách từ đầu đến cuối để đếm số lần xuất hiện. Nếu số lần **$\ge 2$** thì lưu cặp `(mã, số_lần)`, cuối cùng sắp xếp danh sách kết quả theo mã tăng dần.

### Giải pháp 2:

Dùng một `dict` tên `counts` để lưu `{mã: số_lần_xuất_hiện}`. Chỉ cần duyệt danh sách **đúng 1 vòng** để cập nhật bộ đếm (`counts[code] = counts.get(code, 0) + 1`), sau đó lọc các khóa có giá trị **$\ge 2$** và sắp xếp tăng dần.

## 4. So sánh

| Tiêu chí                 | Giải pháp 1                                                                                                 | Giải pháp 2                                                                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tốc độ (Big-O, số đo) | **$O(n^2)$**                                                                                          | **$O(n + m \log m)$**                                                                                                                       |
| Bộ nhớ phụ              | **$O(1)$**                                                                                            | **$O(n)$**                                                                                                                                  |
| Độ dễ đọc             | Trực quan, dễ hình dung ngay                                                                               | Rất cao, mạch lạc và tự nhiênngắn g                                                                                                          |
| Dễ bảo trì              | **Khó mở rộng hơn** vì logic đếm và logic lọc bị gộp chung trong các vòng lặp lồng nhau. | **Rất dễ bảo trì và nâng cấp** nhờ tách biệt hoàn toàn pha **thống kê tần suất** và pha  **lọc điều kiện** . |
| Phù hợp lô 200.000 mã  | Không đạt vì tốn hàng chục tỷ phép so sánh, mất nhiều phút                                      | Đạt vì chạy dưới 0,2–0,5 giây, thỏa yêu cầu **$< 2$** giây                                                                     |

Phiên bản Python, máy đo: Python 3.15.2 – Dell Inspiron 3543 (Intel Core i5-5200U, RAM 8GB)

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ------------------ | ------------------ |
| 1.000 | 115.25             | 0.24               |
| 2.000 | 404.32             | 0.44               |
| 4.000 | 1529.85            | 1.57               |

Lựa chọn và lý do: 

**Lựa chọn:** **Giải pháp 2** (dùng `dict` đếm tần suất).

**Lý do:** Với lô 200.000 voucher (gấp 50 lần mốc `4.000`), Giải pháp 1 có độ phức tạp **$O(n^2)$** nên thời gian ước tính tăng gấp **$50^2 = 2.500$** lần so với mốc `4.000` (khoảng **$1,53\text{ s} \times 2.500 \approx 3.825\text{ giây}$**, hơn 1 giờ), hoàn toàn không khả thi. Trong khi đó, Giải pháp 2 có độ phức tạp tuyến tính **$O(n)$** nên chỉ mất khoảng **0,05 – 0,1 giây** (đạt tốt yêu cầu dưới 2 giây), còn lượng bộ nhớ phụ cho 200.000 mã trong từ điển chỉ tốn vài chục MB nên hoàn toàn không đáng kể.
