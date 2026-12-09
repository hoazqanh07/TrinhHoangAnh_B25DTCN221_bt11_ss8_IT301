# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code`: `str`, `title`: `str` | `"Đã thêm: <CODE> - <title>"` | Trùng mã: `"Bài <CODE> đã có trong danh sách phát."` |
| `insert_after(after_code, code, title)` | `after_code`: `str`, `code`: `str`, `title`: `str` | `"Đã chèn: <CODE> - <title> (sau <AFTER_CODE>)"` | - Trùng mã (kiểm tra trước): `"Bài <CODE> đã có trong danh sách phát."`<br>- Thiếu mốc / DS rỗng: `"Không tìm thấy bài <AFTER_CODE> để chèn sau."` |
| `move_to_top(code)` | `code`: `str` | `"Đã đưa lên đầu: <CODE> - <title>"` | - Đã ở đầu (kể cả DS 1 bài): `"Bài <CODE> đã ở đầu danh sách phát."`<br>- Không thấy / DS rỗng: `"Không tìm thấy bài <CODE> trong danh sách phát."` |
| `to_lines()` | Không có | `["1. <CODE> - <title>", ...]` | DS rỗng: `["Danh sách phát đang trống."]` |

## 2. Giải pháp

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự

- Thứ tự đúng: Gán `new_node.next = anchor.next` trước, sau đó mới gán `anchor.next = new_node` (nếu `anchor == self.tail` thì cập nhật `self.tail = new_node`).
- Nếu gán ngược thứ tự (`anchor.next = new_node` trước): sẽ mất địa chỉ của node phía sau `anchor`, khiến `new_node.next` tự trỏ vào chính nó và làm rơi toàn bộ phần đuôi danh sách:

Trước khi chèn:  [anchor] ---> [node_sau] ---> ...
1. Gán ngược anchor.next = new_node trước: [anchor] ---> [new_node] (mất [node_sau])
2. Gán tiếp new_node.next = anchor.next:   [anchor] ---> [new_node] (tự trỏ chính nó)

### move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)

- Node cần giữ khi duyệt: giữ con trỏ `prev` (node ngay trước `curr`) để nối `prev.next = curr.next`.
- Trường hợp 1 — Bài ở giữa (`curr != self.tail`): sửa `prev.next = curr.next`, `curr.next = self.head`, `self.head = curr`.
  Trước: head -> [A] (prev) -> [B] (curr) -> [C] -> None
  Sau:   head -> [B] (curr) -> [A] (prev) -> [C] -> None
- Trường hợp 2 — Bài ở cuối (`curr == self.tail`): sửa `prev.next = None`, `self.tail = prev`, `curr.next = self.head`, `self.head = curr`.
  Trước: head -> [A] -> [B] (prev) -> [C] (curr, tail) -> None
  Sau:   head -> [C] (curr) -> [A] -> [B] (prev, tail) -> None

## 3. Mã giả

### insert_after

1. Chuẩn hóa `after_code`, `code` (`strip().upper()`) và `title` (`strip()`).
2. Nếu đã có bài mang mã `code` -> trả về `"Bài " + code + " đã có trong danh sách phát."`.
3. Tìm node `anchor` mang mã `after_code`. Nếu không thấy (`None`) -> trả về `"Không tìm thấy bài " + after_code + " để chèn sau."`.
4. Tạo `new_node` chứa `code + " - " + title`.
5. Gán `new_node.next = anchor.next`, sau đó `anchor.next = new_node`.
6. Nếu `anchor == self.tail` -> gán `self.tail = new_node`.
7. Tăng `self.size += 1` và trả về `"Đã chèn: " + new_node.value + " (sau " + after_code + ")"`.

### move_to_top

1. Chuẩn hóa `code` (`strip().upper()`).
2. Nếu `self.head` là `None` -> trả về `"Không tìm thấy bài " + code + " trong danh sách phát."`.
3. Nếu mã của `self.head == code` -> trả về `"Bài " + code + " đã ở đầu danh sách phát."`.
4. Duyệt từ `prev = self.head`, `curr = self.head.next` cho tới khi gặp mã `code` hoặc hết danh sách.
5. Nếu `curr` là `None` -> trả về `"Không tìm thấy bài " + code + " trong danh sách phát."`.
6. Gán `prev.next = curr.next`. Nếu `curr == self.tail` -> lùi `self.tail = prev`.
7. Gán `curr.next = self.head`, cập nhật `self.head = curr` và trả về `"Đã đưa lên đầu: " + curr.value`.

## 4. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(n) | Duyệt kiểm tra trùng mã mất O(n); gắn node vào `tail` mất O(1). |
| `insert_after` | O(n) | Duyệt kiểm tra trùng mã và tìm bài mốc mất O(n); đổi 2 liên kết mất O(1). |
| `move_to_top` | O(n) | Duyệt từ `head` để tìm `prev` và `curr` mất O(n); gỡ và đưa lên đầu mất O(1). |
| `to_lines` | O(n) | Duyệt đúng 1 lượt qua n node để tạo danh sách hiển thị. |

Trong `move_to_top`: phần tìm tốn O(n), phần gỡ và nối tốn O(1).

So với list Python: cả hai đều tốn O(n) ở bước tìm bài theo mã, nhưng sau khi tìm thấy thì danh sách liên kết đơn chỉ tốn O(1) để đổi con trỏ, còn list Python tốn O(n) để dời hàng loạt phần tử phía sau (khi chèn giữa) hoặc phía trước (khi đưa bài lên đầu).