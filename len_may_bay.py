"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    text = text.strip().upper()
    if len(text) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_text = text[:-1]
    letter = text[-1]
    if not row_text.isdigit() or letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_text)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    name = name.strip().lower()
    for i in range(len(GROUPS)):
        if name == GROUPS[i].lower():
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    if len(ticket) != 6 or ticket[:2] != "VJ" or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")
    rank = group_rank(group)
    group = GROUPS[rank]
    seat = seat.strip().upper()
    parse_seat(seat)
    for passenger in passengers:
        if passenger[2] == seat:
            raise ValueError(f"Ghế {seat} đã có người")
    passengers.append([ticket, group, seat])
    return ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = []
    for passenger in passengers:
        result.append(passenger[:])
    for i in range(1, len(result)):
        current = result[i]
        current_group = group_rank(current[1])
        current_row, current_letter = parse_seat(current[2])
        j = i - 1
        while j >= 0:
            previous = result[j]
            previous_group = group_rank(previous[1])
            previous_row, previous_letter = parse_seat(previous[2])
            if previous_group < current_group:
                break
            if previous_group == current_group and previous_row > current_row:
                break
            if previous_group == current_group and previous_row == current_row and previous_letter < current_letter:
                break
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    k_text = str(k_text).strip()
    if not k_text.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    k = int(k_text)
    if k < 1 or k > len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    ordered = boarding_order(passengers)
    tickets = []
    for i in range(k):
        tickets.append(ordered[i][0])
    for ticket in tickets:
        for passenger in passengers:
            if passenger[0] == ticket:
                passengers.remove(passenger)
                break
    return tickets
