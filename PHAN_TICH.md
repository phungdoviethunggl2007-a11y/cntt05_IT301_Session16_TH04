# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thứ tự lên máy bay | Không có dữ liệu nhập | In danh sách khách theo thứ tự ưu tiên: nhóm, hàng ghế giảm dần, chữ ghế tăng dần | Không còn khách chờ |
| Check-in | `ticket` (str), `group` (str), `seat` (str) | Thêm hành khách vào danh sách, in `Đã check-in VJ1007` | Mã vé phải có dạng VJ và 4 chữ số; Hành khách đã check-in: <mã>; Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F; Ghế <ghế> đã có người |
| Mời khách lên máy bay | `k_text` (str) | Xóa k khách đầu danh sách chờ, in `Mời lên máy bay: <mã>, <mã>` | Số khách phải từ 1 đến <n> |
| Thoát | Không có dữ liệu nhập | In `Còn <n> khách chờ. Tạm biệt!` và kết thúc chương trình | Không có |

### Các trường hợp kiểm tra dữ liệu

- Mã vé phải có dạng `VJ` và 4 chữ số, không phân biệt hoa thường.
- Nhóm chỉ nhận `Hỗ trợ đặc biệt`, `SkyBoss`, `Thường`, không phân biệt hoa thường.
- Ghế gồm hàng từ 1 đến 40 và chữ từ A đến F, không phân biệt hoa thường.
- Không cho phép hai hành khách có cùng mã vé hoặc cùng ghế.
- Số khách muốn mời phải là số nguyên từ 1 đến số khách đang chờ.
- Dữ liệu nhập chữ thường hoặc có khoảng trắng đầu cuối được chuẩn hóa trước khi lưu.

## 2. Luồng chương trình

### Các bước thực hiện

1. Khởi tạo danh sách hành khách bằng hàm `make_passengers()`.
2. Hiển thị menu chính gồm 4 chức năng.
3. Nhận lựa chọn của người dùng.
4. Xử lý theo chức năng:
   - Chọn 1: Gọi `boarding_order()` để tạo danh sách mới đã sắp xếp và in kết quả.
   - Chọn 2: Nhập mã vé, nhóm và ghế; gọi `check_in()` để kiểm tra dữ liệu và thêm khách.
   - Chọn 3: Nhập số khách muốn mời; gọi `board()` để lấy khách theo thứ tự và xóa khỏi danh sách chờ.
   - Chọn 4: In số khách còn chờ và kết thúc chương trình.
5. Nếu dữ liệu không hợp lệ, bắt lỗi `ValueError`, in thông báo bắt đầu bằng `Lỗi:` và tiếp tục menu.
6. Nếu lựa chọn menu không hợp lệ, in thông báo lỗi và quay lại menu.

### Mã giả

```text
BẮT ĐẦU
    passengers = make_passengers()

    LẶP VÔ HẠN
        HIỂN THỊ MENU
        NHẬP choice

        NẾU choice = 1
            ordered = boarding_order(passengers)
            NẾU danh sách rỗng
                IN "Không còn khách chờ"
            NGƯỢC LẠI
                IN danh sách ordered

        NẾU choice = 2
            NHẬP ticket, group, seat
            THỬ check_in(passengers, ticket, group, seat)
                IN kết quả check-in
            NẾU LỖI
                IN "Lỗi:" và thông báo

        NẾU choice = 3
            NHẬP k
            THỬ board(passengers, k)
                IN danh sách mã vé được mời
            NẾU LỖI
                IN "Lỗi:" và thông báo

        NẾU choice = 4
            IN số khách còn chờ
            THOÁT VÒNG LẶP

        NẾU KHÔNG
            IN thông báo lựa chọn không hợp lệ

KẾT THÚC
```

## 3. Khóa so sánh ba tiêu chí

Có 3 tiêu chí sắp xếp theo thứ tự ưu tiên:

| Tiêu chí | Thứ tự | Ý nghĩa |
|---|---|---|
| Nhóm khách | Tăng dần | Hỗ trợ đặc biệt trước, SkyBoss thứ hai, Thường cuối |
| Hàng ghế | Giảm dần | Hàng cuối máy bay lên trước |
| Chữ ghế | Tăng dần | A trước B, B trước C ... F |

### Chuyển nhóm thành số ưu tiên

| Nhóm | Giá trị |
|---|---:|
| Hỗ trợ đặc biệt | 0 |
| SkyBoss | 1 |
| Thường | 2 |

### Khóa so sánh

Sử dụng khóa:

```python
(group_rank, -seat_row, seat_letter)
```

Trong đó:
- `group_rank`: thứ tự ưu tiên của nhóm.
- `-seat_row`: đổi hàng ghế thành số âm để hàng lớn đứng trước khi so sánh tăng dần.
- `seat_letter`: so sánh chữ ghế theo thứ tự A đến F.

Ví dụ:

| Hành khách | Khóa so sánh |
|---|---|
| Hỗ trợ đặc biệt - 18B | `(0, -18, 'B')` |
| SkyBoss - 2A | `(1, -2, 'A')` |
| SkyBoss - 1C | `(1, -1, 'C')` |
| Thường - 31A | `(2, -31, 'A')` |
| Thường - 31F | `(2, -31, 'F')` |
| Thường - 12C | `(2, -12, 'C')` |

Hai hành khách được so sánh lần lượt theo nhóm, hàng ghế và chữ ghế. Tiêu chí sau chỉ được xét khi tiêu chí trước bằng nhau.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Ý tưởng giải thuật

Insertion Sort là thuật toán sắp xếp bằng cách chia danh sách thành hai phần: phần đã sắp xếp và phần chưa sắp xếp.

Ở mỗi lượt:
1. Lấy một hành khách ở phần chưa sắp xếp.
2. So sánh với các hành khách đứng trước.
3. Dịch chuyển những hành khách có thứ tự ưu tiên thấp hơn sang phải.
4. Chèn hành khách đang xét vào vị trí phù hợp.
5. Lặp lại cho đến hết danh sách.

### 4.2. Mã giả

```text
FOR i từ 1 đến n - 1
    current = danh sách[i]
    j = i - 1

    WHILE j >= 0 và danh sách[j] đứng sau current
        danh sách[j + 1] = danh sách[j]
        j = j - 1

    danh sách[j + 1] = current
```

Điều kiện đứng sau được xác định bằng 3 tiêu chí:
- Nhóm có giá trị lớn hơn.
- Cùng nhóm nhưng hàng ghế nhỏ hơn.
- Cùng nhóm, cùng hàng nhưng chữ ghế lớn hơn.
### 4.3. Lưu đồ
```text
          BẮT ĐẦU
              |
       Sao chép danh sách
              |
           i = 1
              |
          i < n ?
          /     \
       Đúng     Sai
        |         |
   current = A[i] KẾT THÚC
   j = i - 1
        |
   j >= 0 và A[j]
   đứng sau current?
       /       \
     Đúng      Sai
      |          |
 A[j+1] = A[j]   |
 j = j - 1       |
      |          |
      +----------+
         |
 A[j+1] = current
         |
      i = i + 1
         |
    Quay lại i < n
```

### 4.4. Chạy tay trên 6 khách mẫu
**Danh sách ban đầu:**
| Vị trí | Mã vé | Nhóm | Ghế |
|---:|---|---|---|
| 1 | VJ1001 | Thường | 12C |
| 2 | VJ1002 | SkyBoss | 2A |
| 3 | VJ1003 | Thường | 31F |
| 4 | VJ1004 | Hỗ trợ đặc biệt | 18B |
| 5 | VJ1005 | Thường | 31A |
| 6 | VJ1006 | SkyBoss | 1C |
**Lần 1: Xét VJ1002**
- VJ1002 thuộc SkyBoss, ưu tiên cao hơn VJ1001 thuộc Thường.
- Dịch VJ1001 sang phải.
- Chèn VJ1002 vào vị trí đầu tiên.
Kết quả: VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006.
**Lần 2: Xét VJ1003**
- VJ1003 và VJ1001 cùng nhóm Thường.
- Hàng 31 lớn hơn hàng 12 nên VJ1003 đứng trước VJ1001.
Kết quả: VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006.
**Lần 3: Xét VJ1004**
- VJ1004 thuộc Hỗ trợ đặc biệt, có mức ưu tiên cao nhất.
- Dịch các hành khách phía trước sang phải.
- Chèn VJ1004 vào đầu danh sách.
Kết quả: VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006.
**Lần 4: Xét VJ1005**
- VJ1005 và VJ1003 cùng nhóm Thường, cùng hàng 31.
- Chữ A đứng trước chữ F.
- Chèn VJ1005 trước VJ1003.
Kết quả: VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006.
**Lần 5: Xét VJ1006**
- VJ1006 thuộc SkyBoss.
- VJ1004 thuộc Hỗ trợ đặc biệt nên vẫn đứng trước.
- VJ1002 và VJ1006 cùng SkyBoss.
- Hàng 2 lớn hơn hàng 1 nên VJ1002 đứng trước VJ1006.
Kết quả cuối cùng:
| Vị trí | Mã vé | Nhóm | Ghế |
|---:|---|---|---|
| 1 | VJ1004 | Hỗ trợ đặc biệt | 18B |
| 2 | VJ1002 | SkyBoss | 2A |
| 3 | VJ1006 | SkyBoss | 1C |
| 4 | VJ1005 | Thường | 31A |
| 5 | VJ1003 | Thường | 31F |
| 6 | VJ1001 | Thường | 12C |

### 4.5. Độ phức tạp
| Trường hợp | Độ phức tạp | Giải thích |
|---|---|---|
| Tốt nhất | O(n) | Danh sách gần như đã sắp xếp |
| Trung bình | O(n²) | Phải so sánh và dịch chuyển nhiều phần tử |
| Xấu nhất | O(n²) | Danh sách ngược thứ tự cần sắp xếp |
| Bộ nhớ phụ | O(n) | Tạo danh sách mới để không thay đổi danh sách gốc |

