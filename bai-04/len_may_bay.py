import re

CODE_PATTERN = re.compile(r"^VJ\d{4}$")
SEAT_PATTERN = re.compile(r"^([1-9]|[1-3]\d|40)([A-F])$")

GROUP_ORDER = {
    "hỗ trợ đặc biệt": (0, "Hỗ trợ đặc biệt"),
    "skyboss": (1, "SkyBoss"),
    "thường": (2, "Thường"),
}


def make_passengers():
    return [
        ["VJ1001", "Thường", "12C"],
        ["VJ1002", "SkyBoss", "2A"],
        ["VJ1003", "Thường", "31F"],
        ["VJ1004", "Hỗ trợ đặc biệt", "18B"],
        ["VJ1005", "Thường", "31A"],
        ["VJ1006", "SkyBoss", "1C"],
    ]


def normalize_code(code):
    if not isinstance(code, str):
        return None
    val = code.strip().upper()
    return val if CODE_PATTERN.match(val) else None


def normalize_group(group):
    if not isinstance(group, str):
        return None
    key = " ".join(group.strip().lower().split())
    return GROUP_ORDER.get(key)


def normalize_seat(seat):
    if not isinstance(seat, str):
        return None
    val = seat.strip().upper()
    m = SEAT_PATTERN.match(val)
    if not m:
        return None
    return val, int(m.group(1)), m.group(2)


def _sort_key(passenger):
    _, group, seat = passenger
    rank, _ = GROUP_ORDER[group.lower()]
    seat_norm, row, col = normalize_seat(seat)
    return (rank, -row, col)


def sort_insertion(passengers):
    copied = [list(p) for p in passengers]
    for i in range(1, len(copied)):
        current = copied[i]
        key_current = _sort_key(current)
        j = i - 1
        while j >= 0 and _sort_key(copied[j]) > key_current:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = current
    return copied


def check_in(passengers, code, group, seat):
    code_norm = normalize_code(code)
    if code_norm is None:
        return False, "Mã vé phải có dạng VJ và 4 chữ số"

    group_info = normalize_group(group)
    if group_info is None:
        return False, "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    _, group_norm = group_info

    seat_info = normalize_seat(seat)
    if seat_info is None:
        return False, "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    seat_norm, _, _ = seat_info

    for p_code, _, p_seat in passengers:
        if p_code == code_norm:
            return False, f"Hành khách đã check-in: {code_norm}"
        if p_seat == seat_norm:
            return False, f"Ghế {seat_norm} đã có người"

    passengers.append([code_norm, group_norm, seat_norm])
    return True, f"Đã check-in {code_norm}"


def board_passengers(passengers, k):
    n = len(passengers)
    if n == 0 or isinstance(k, bool):
        return False, f"Số khách phải từ 1 đến {n}"

    if isinstance(k, int):
        k_val = k
    elif isinstance(k, str):
        s = k.strip()
        if not s.isdigit():
            return False, f"Số khách phải từ 1 đến {n}"
        k_val = int(s)
    else:
        return False, f"Số khách phải từ 1 đến {n}"

    if not (1 <= k_val <= n):
        return False, f"Số khách phải từ 1 đến {n}"

    ordered = sort_insertion(passengers)
    boarded = ordered[:k_val]
    boarded_codes = {p[0] for p in boarded}

    # Xóa các khách đã mời khỏi danh sách chờ gốc
    passengers[:] = [p for p in passengers if p[0] not in boarded_codes]
    codes_text = ", ".join(p[0] for p in boarded)
    return True, f"Mời lên máy bay: {codes_text}"