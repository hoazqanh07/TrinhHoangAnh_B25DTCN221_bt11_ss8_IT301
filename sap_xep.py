"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _find_node(self, clean_code):
        """Tìm và trả về node có mã clean_code, không thấy thì trả về None."""
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == clean_code:
                return current
            current = current.next
        return None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()

        if self._find_node(clean_code) is not None:
            return f"Bài {clean_code} đã có trong danh sách phát."

        song_text = f"{clean_code} - {clean_title}"
        new_node = Node(song_text)

        # Nối node mới vào cuối danh sách và cập nhật head, tail
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {song_text}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        clean_after = after_code.strip().upper()
        clean_code = code.strip().upper()
        clean_title = title.strip()

        # Bẫy 1: Kiểm tra trùng mã trước khi tìm bài mốc
        if self._find_node(clean_code) is not None:
            return f"Bài {clean_code} đã có trong danh sách phát."

        # Bẫy 2: Tìm bài mốc (danh sách rỗng cũng trả về None)
        anchor = self._find_node(clean_after)
        if anchor is None:
            return f"Không tìm thấy bài {clean_after} để chèn sau."

        song_text = f"{clean_code} - {clean_title}"
        new_node = Node(song_text)

        # Nối đuôi node mới trước, sau đó mới bẻ liên kết của node mốc
        new_node.next = anchor.next
        anchor.next = new_node

        # Bẫy 3: Nếu chèn sau node cuối thì dời tail sang node mới
        if anchor is self.tail:
            self.tail = new_node

        self.size += 1
        return f"Đã chèn: {song_text} (sau {clean_after})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        clean_code = code.strip().upper()

        # Bẫy 5a: Danh sách đang trống
        if self.head is None:
            return f"Không tìm thấy bài {clean_code} trong danh sách phát."

        # Bẫy 5b: Bài cần đưa lên đang ở đầu danh sách
        if self.head.value.split(" - ", 1)[0] == clean_code:
            return f"Bài {clean_code} đã ở đầu danh sách phát."

        prev = self.head
        curr = self.head.next
        while curr is not None and curr.value.split(" - ", 1)[0] != clean_code:
            prev = curr
            curr = curr.next

        # Bẫy 5c: Không tìm thấy mã bài
        if curr is None:
            return f"Không tìm thấy bài {clean_code} trong danh sách phát."

        # Gỡ curr khỏi vị trí hiện tại
        prev.next = curr.next

        # Bẫy 4: Nếu gỡ node cuối thì lùi tail về prev
        if curr is self.tail:
            self.tail = prev

        # Nối chính node curr vào đầu danh sách
        curr.next = self.head
        self.head = curr

        return f"Đã đưa lên đầu: {curr.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        index = 1
        current = self.head
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)