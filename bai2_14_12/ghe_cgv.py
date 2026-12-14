"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    # Kiểm tra kiểu int (loại trừ bool vì bool là lớp con của int trong Python) và miền giá trị
    valid_rows = isinstance(rows, int) and not isinstance(rows, bool) and 1 <= rows <= 26
    valid_cols = isinstance(cols, int) and not isinstance(cols, bool) and 1 <= cols <= 30
    if not (valid_rows and valid_cols):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    cleaned = text.strip().upper()
    if len(cleaned) < 2:
        raise ValueError("Ghế không hợp lệ")

    row_char = cleaned[0]
    col_part = cleaned[1:]
    # Ký tự đầu phải là chữ cái A-Z và phần còn lại chỉ gồm chữ số ASCII (không chứa dấu '-' hay chữ cái)
    if not ("A" <= row_char <= "Z") or not (col_part.isascii() and col_part.isdigit()):
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(row_char) - ord("A")
    col_index = int(col_part) - 1

    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0
    if not (0 <= row_index < num_rows) or not (0 <= col_index < num_cols):
        raise ValueError("Ghế ngoài phòng chiếu")

    return (row_index, col_index)


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row_index, col_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{col_index + 1}"
    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row_index][col_index] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row_index, col_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{col_index + 1}"
    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row_index][col_index] = "."
    return seat_name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    free_seats = sum(row.count(".") for row in hall)
    total_seats = sum(len(row) for row in hall)
    return (free_seats, total_seats)


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        return None
    if not hall or k > len(hall[0]):
        return None

    for row_index, row in enumerate(hall):
        consecutive_free = 0
        for col_index, seat_state in enumerate(row):
            if seat_state == ".":
                consecutive_free += 1
                if consecutive_free == k:
                    row_letter = chr(65 + row_index)
                    start_seat = f"{row_letter}{col_index - k + 2}"
                    end_seat = f"{row_letter}{col_index + 1}"
                    return (start_seat, end_seat)
            else:
                consecutive_free = 0
    return None
