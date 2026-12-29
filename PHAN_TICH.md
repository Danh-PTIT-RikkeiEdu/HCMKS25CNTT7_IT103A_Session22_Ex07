# Phân tích và thiết kế: đếm cách dùng hết mã giảm giá Sendo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá sản phẩm | Không cần nhập | Danh sách giá và Có n sản phẩm | Kho rỗng vẫn in Có 0 sản phẩm |
| 2. Chọn giải pháp | Số 1 hoặc 2 (chuỗi) | Đang dùng giải pháp 1 hoặc 2 | Lỗi: Giải pháp phải là 1 hoặc 2 |
| 3. Đếm cho một mã giảm giá | Giá trị mã (chuỗi số) | Mã giá trị: c cách ghép | Kho 0 hoặc 1 sản phẩm trả 0; sai số báo Mã giảm giá phải là số nguyên từ 1 đến 100000 |
| 4. Đếm cho nhiều mã | Các mã cách nhau bởi dấu chấm phẩy | Từng dòng Mã giá trị: c cách ghép | Rỗng báo Chưa nhập mã giảm giá nào; sai mã thứ k báo Mã thứ k |
| 5. Đo so sánh hai giải pháp | Không cần nhập | Bảng n, ms giải pháp 1, ms giải pháp 2 | Không có |
| 6. Thoát | Số 6 (chuỗi) | Tạm biệt! | Ngoài 1-6 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Tạo danh sách giá mẫu 10 sản phẩm và chọn mặc định giải pháp 2.
2. Lặp hiển thị menu và xử lý lựa chọn 1 đến 6 bằng match case.
3. Gọi hàm xử lý tương ứng; nếu có ValueError thì in Lỗi kèm thông báo rồi quay lại menu.
4. Chọn 6 để in Tạm biệt! và thoát.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

- Giải pháp 1 (O(n^2)): Thử mọi cặp chỉ số i < j, nếu prices[i] + prices[j] == voucher thì tăng biến đếm.
- Giải pháp 2 (O(n)): Dùng từ điển freq lưu số lần xuất hiện của mỗi mức giá đã đi qua. Ở mỗi sản phẩm: tra trước need = voucher - price trong freq để cộng thêm freq[need] vào tổng số cách (vì mỗi sản phẩm trước đó có giá need ghép với sản phẩm hiện tại tạo thành 1 cặp hợp lệ riêng), sau đó mới ghi nhận price vào freq (tra trước ghi sau để không tự ghép với chính nó).

Hình minh họa với mã 200:

    120(0), 80(1), 200(2), 120(3), 150(4), 50(5), 80(6), 120(7), 170(8), 100(9)
    - ba số 120 với hai số 80 -> 3 * 2 = 6 cách
    - 150 + 50 -> 1 cách
    Tổng cộng = 7 cách.

Mã giả giải pháp 2:

    freq = {}, dem = 0
    duyet p trong prices:
        need = voucher - p
        neu need trong freq: dem = dem + freq[need]
        tang freq[p] len 1
    tra ve dem

## 4. Chạy tay giải pháp 2 với mã 240

| Giá đang xét | Giá cần tìm | Cộng thêm | Tổng số cách | Từ điển sau bước |
|---|---|---|---|---|
| 120 | 120 | 0 | 0 | {120: 1} |
| 80 | 160 | 0 | 0 | {120: 1, 80: 1} |
| 200 | 40 | 0 | 0 | {120: 1, 80: 1, 200: 1} |
| 120 | 120 | 1 | 1 | {120: 2, 80: 1, 200: 1} |
| 150 | 90 | 0 | 1 | {..., 150: 1} |
| 50 | 190 | 0 | 1 | {..., 50: 1} |
| 80 | 160 | 0 | 1 | {120: 2, 80: 2, ...} |
| 120 | 120 | 2 | 3 | {120: 3, 80: 2, ...} |
| 170 | 70 | 0 | 3 | {..., 170: 1} |
| 100 | 140 | 0 | 3 | {..., 100: 1} |

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | Chậm, O(n^2) | Rất nhanh, O(n) |
| Bộ nhớ phụ | O(1) | O(n) cho từ điển tần suất |
| Độ dễ đọc | Rất dễ hiểu | Ngắn, dễ hiểu với một vòng lặp |
| Dễ bảo trì | Dễ dùng làm chuẩn kiểm thử | Dễ bảo trì |
| Phù hợp bối cảnh | Chỉ hợp gian hàng rất nhỏ | Phù hợp gian hàng 200.000 sản phẩm |

Python 3.15.2, MSI GF65

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500 | 4.0 | 0.06 |
| 1000 | 14.9 | 0.14 |
| 2000 | 76.5 | 0.39 |

Nhận xét: khi n tăng gấp đôi, giải pháp 1 tăng khoảng 4 lần (4.0 -> 14.9 -> 76.5 ms), còn giải pháp 2 tăng khoảng 2 lần và dưới 1 ms.

## 6. Lựa chọn

Chọn giải pháp 2 làm mặc định vì chạy trong O(n), đáp ứng ngay tức thì cả với gian hàng 200.000 sản phẩm.

Nguồn đã đọc:
1. Google AI
