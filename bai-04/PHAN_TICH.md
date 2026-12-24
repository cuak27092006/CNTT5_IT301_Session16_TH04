## 1. Input / Output & Bẫy dữ liệu
- Mã vé chuẩn: `VJ` + 4 chữ số (`vj1007` -> `VJ1007`).
- Nhóm chuẩn (không phân biệt hoa thường): `Hỗ trợ đặc biệt` (rank 0), `SkyBoss` (rank 1), `Thường` (rank 2).
- Ghế chuẩn: hàng `1..40` + chữ `A..F` (`25d` -> `25D`).
- Lỗi chuẩn (in sau `Lỗi:`):
  - `Mã vé phải có dạng VJ và 4 chữ số`
  - `Hành khách đã check-in: <mã>`
  - `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`
  - `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`
  - `Ghế <ghế> đã có người`
  - `Số khách phải từ 1 đến <n>`

| Chức năng | Input | Output thường | Bẫy xử lý |
| :--- | :--- | :--- | :--- |
| 1. Xem thứ tự | `passengers` | Danh sách xếp theo khóa | Rỗng -> `Không còn khách chờ`; không sửa `passengers` |
| 2. Check-in | `passengers`, `code`, `group`, `seat` | `Đã check-in <mã>` | Sai định dạng / trùng mã / trùng ghế không đổi danh sách |
| 3. Mời k khách | `passengers`, `k` | `Mời lên máy bay: <mã>, <mã>` | `k` sai hoặc ngoài `[1, n]` báo lỗi; hợp lệ thì xóa khỏi danh sách |
| 4. Thoát | `4` | Dừng chương trình | Không lỗi |

## 2. Khóa so sánh 3 tiêu chí
Dùng tuple khóa cho Insertion sort:
`(group_rank, -row, seat_letter)`
- `group_rank`: `0` (Hỗ trợ đặc biệt), `1` (SkyBoss), `2` (Thường) — tăng dần.
- `-row`: đảo dấu số hàng (`1..40`) để hàng lớn (ví dụ `31`) đứng trước hàng nhỏ (`12`) mà vẫn dùng phép `<` chuẩn.
- `seat_letter`: `'A'..'F'` — tăng dần (`31A` trước `31F`).

## 3. Insertion sort trên bản chép & Lưu đồ
1. Sao chép từng phần tử: `copied = [list(p) for p in passengers]`.
2. Với `i` từ `1` đến `len(copied) - 1`:
   - Giữ `current = copied[i]`, `key_cur = sort_key(current)`.
   - Dịch các phần tử `copied[j]` có `sort_key(copied[j]) > key_cur` sang phải (`j` giảm từ `i - 1` về `0`).
   - Đặt `copied[j + 1] = current`.

Lưu đồ:
`Bắt đầu -> Chép list -> i = 1 -> (i < n?) --No--> Trả về copied`
`         |Yes`
`   current = copied[i]; j = i - 1`
`   lặp khi j >= 0 và key(copied[j]) > key(current): copied[j+1] = copied[j]; j -= 1`
`   copied[j+1] = current; i += 1`

Chạy tay 6 khách mẫu (sau mỗi bước `i`):
- `i=1`: `VJ1002` trước `VJ1001`
- `i=2`: `VJ1003` vào sau `VJ1001` (hàng 31 > 12)
- `i=3`: `VJ1004` lên đầu (`Hỗ trợ đặc biệt`)
- `i=4`: `VJ1005` vào trước `VJ1003` (`31A` trước `31F`)
- `i=5`: `VJ1006` vào sau `VJ1002` (`SkyBoss`, hàng 1 < 2)