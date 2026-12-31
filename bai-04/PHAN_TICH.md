# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem mã | Không có | Danh sách mã và số lượng | Danh sách rỗng in Có 0 mã |
| Kiểm tra lô | Chuỗi mã | Không có mã lặp hoặc vị trí cặp lặp đầu tiên | Chuẩn hóa trước khi so, báo lỗi nếu mã sai hoặc lô rỗng |
| Nhập lô | Chuỗi mã | Số mã thêm, số mã trùng và danh sách mã bị bỏ | Bỏ mã trùng theo thứ tự gặp, lô sai không thêm mã nào |
| Tra mã | Chuỗi mã | Vị trí từ 1 hoặc chưa có mã | Lỗi: Mã đơn không hợp lệ nếu sai dạng |
| Thoát | Lựa chọn 5 | Tổng số mã và lời chào | Lựa chọn ngoài 1-5 báo không hợp lệ |

## 2. Luồng chương trình

Khởi tạo stock, known, positions → In menu → Nhập lựa chọn → Kiểm tra dữ liệu → Gọi hàm tương ứng → In kết quả → Quay lại menu, chọn 5 thì thoát

Lô rỗng báo Lỗi: Lô không có mã nào, mã sai báo Lỗi: Mã đơn không hợp lệ kèm mã nhập, không thay đổi dữ liệu

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

- B1: Tạo từ điển seen rỗng
- B2: Duyệt từng mã đã chuẩn hóa từ trái sang phải
- B3: Nếu mã đã có thì trả vị trí cũ và vị trí hiện tại tính từ 1
- B4: Nếu chưa có thì lưu vị trí vào seen rồi duyệt tiếp
- B5: Hết lô thì trả None

Lưu đồ: Bắt đầu → Tạo seen → Còn mã? → Không: trả None; Có: mã đã gặp? → Có: trả cặp vị trí; Không: lưu vị trí → Duyệt mã tiếp

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | AH000201 | Chưa | {201: 1} |
| 2 | AH000202 | Chưa | {201: 1, 202: 2} |
| 3 | AH000203 | Chưa | {201: 1, 202: 2, 203: 3} |
| 4 | AH000202 | Rồi | Giữ nguyên, trả (2, 4) |
| 5 | AH000201 | Không duyệt | Đã kết thúc |

Các khóa trong bảng được viết tắt cho dễ nhìn

## 4. Ba cấu trúc dữ liệu song song

- stock là list để lưu và hiển thị mã theo thứ tự nhập
- known là set để kiểm tra mã đã có hay chưa
- positions là dict để tra vị trí mã nhanh
- Khi thêm mã mới cần cập nhật cả ba, mã trùng hoặc lô sai không cập nhật

## 5. Số phép so và Big-O

Với 200000 mã không lặp, bản cũ so 200000 × 199999 / 2 = 19999900000 lần

| Chức năng | Cách cũ | Cách mới trung bình |
|---|---|---|
| Kiểm tra lô | O(n²) | O(n) |
| Nhập lô | O(nm + n²) | O(n) |
| Tra mã | O(m) | O(1) |

n là số mã trong lô, m là số mã đã có, bộ nhớ phụ kiểm tra lô O(n), bộ nhớ lưu hệ thống O(m) trước khi nhập

Kết quả chạy kiem_tra.py: đạt 4/4 mục, gồm cả lô 200000 mã và menu có dữ liệu sai
