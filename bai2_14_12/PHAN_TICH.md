# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng                  | Dữ liệu nhập (kiểu)          | Kết quả in ra khi hợp lệ                                        | Thông báo trong các bẫy                                                                                                                               |
| -------------------------- | ---------------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Menu chính                 | Lựa chọn `1`-`5` (`str`)     | Thực thi chức năng tương ứng                                    | Nhập sai menu (`x`, `0`, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`                                                                 |
| 1. Xem sơ đồ ghế           | Không nhập gì                | In sơ đồ ghế + dòng `======MÀN HÌNH=====` + `Còn trống a/n ghế` | Bẫy 1 (dùng chung hàng): đặt ghế hàng A không làm đổi hàng khác; `make_hall` sai kích thước báo `Kích thước phòng không hợp lệ`                       |
| 2. Đặt ghế                 | Tên ghế, vd `C5`, `a5` (`str`) | `Đã đặt ghế <GHẾ>.`                                             | Sai dạng (`5B`, `CC5`, rỗng): `Lỗi: Ghế không hợp lệ`; ngoài phòng (`F1`, `A11`, `A0`): `Lỗi: Ghế ngoài phòng chiếu`; đã đặt: `Lỗi: Ghế <GHẾ> đã có người đặt` |
| 3. Hủy ghế                 | Tên ghế, vd `C6`, `c6` (`str`) | `Đã hủy ghế <GHẾ>.`                                             | Sai dạng: `Lỗi: Ghế không hợp lệ`; ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`; ghế trống: `Lỗi: Ghế <GHẾ> chưa được đặt`                               |
| 4. Tìm ghế ngồi cùng nhau  | Số người `k` từ 1-10 (`int`) | `Gợi ý: <ghế đầu> đến <ghế cuối>`                               | Không đủ ghế (kể cả biên cuối hàng/cả hàng): `Không còn đủ ghế liền nhau.`; nhập sai 1-10: `Lỗi: Số người phải là số nguyên từ 1 đến 10`              |
| 5. Thoát                   | `5` (`str`)                  | `Chúc quý khách xem phim vui vẻ!` rồi dừng chương trình         | Không có                                                                                                                                              |

## 2. Luồng chương trình

1. Khởi tạo phòng mẫu `hall = make_sample_hall()` (5 hàng x 10 ghế, đã đặt `A3, A4, C5, C6, C7, E1`).
2. Lặp `while True`:
   - In menu chính (`show_menu()`).
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: in `render(hall)`, gọi `free_count(hall)` và in `Còn trống <a>/<n> ghế`.
   - Nếu `choice == "2"`: đọc tên ghế, gọi `book(hall, seat)` trong `try/except ValueError`; đúng in `Đã đặt ghế <GHẾ>.`, lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: đọc tên ghế, gọi `cancel(hall, seat)` trong `try/except ValueError`; đúng in `Đã hủy ghế <GHẾ>.`, lỗi in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: đọc số người, kiểm tra số nguyên `1 <= k <= 10` (sai in `Lỗi: Số người phải là số nguyên từ 1 đến 10`); gọi `find_block(hall, k)`, ra `None` in `Không còn đủ ghế liền nhau.`, ngược lại in `Gợi ý: <đầu> đến <cuối>`.
   - Nếu `choice == "5"`: in `Chúc quý khách xem phim vui vẻ!` và `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

Cách sai `bad = [["."] * 3] * 2` (2 phần tử cùng trỏ tới 1 list duy nhất):

```text
bad ──> [ ref_0 , ref_1 ]
            |       |
            +---+---+
                v
        [ ".", ".", "." ]   (chỉ có 1 list chung)
```

Cách đúng `hall = [["."] * 3 for _ in range(2)]` (mỗi hàng là 1 list riêng):

```text
hall ──> [ ref_0 , ref_1 ]
             |       |
             |       +──> [ ".", ".", "." ]  (hàng B riêng)
             v
     [ ".", ".", "." ]  (hàng A riêng)
```

Kiểm chứng bằng toán tử `is`:

```python
bad = [["."] * 3] * 2
print(bad[0] is bad[1])    # True  (dùng chung cùng 1 list)

hall = [["."] * 3 for _ in range(2)]
print(hall[0] is hall[1])  # False (2 list độc lập)
```

## 4. Công thức chỉ số và Big-O

Công thức đổi tên ghế `"C5"` sang chỉ số `(row_index, col_index)` tính từ 0 (sau khi `strip().upper()`):

- `row_index = ord(text[0]) - ord("A")` -> với `"C"`: `ord("C") - ord("A") = 67 - 65 = 2`
- `col_index = int(text[1:]) - 1` -> với `"5"`: `5 - 1 = 4`
- Truy cập trực tiếp `hall[2][4]`.

| Thao tác                    | Big-O theo R, C | Lý do                                                                                                  |
| --------------------------- | --------------- | ------------------------------------------------------------------------------------------------------ |
| Đặt ghế (`book`)            | O(1)            | Đổi tên ghế sang `(row, col)` mất O(1) và truy cập trực tiếp `hall[row][col]` theo chỉ số.             |
| Đếm ghế trống (`free_count`)| O(R * C)        | Phải duyệt qua toàn bộ R hàng, mỗi hàng C ghế để đếm số ô `"."`.                                       |
| Tìm khối ghế (`find_block`) | O(R * C)        | Duyệt mỗi hàng đúng một lượt từ trái sang phải; trường hợp xấu nhất duyệt hết toàn bộ `R * C` ghế.     |
