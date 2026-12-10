# Phân tích lỗi: PackingQueue (Tiki)

Mã cũ có **ba lỗi**: `enqueue` không dời `tail`, `peek` đọc `tail`, `dequeue` không đưa `tail` về `None`.

## 1. Chuỗi nút sau ba lần enqueue (mã cũ)

```
lần 1 (rỗng): head = tail = [TK101]
lần 2: tail.next = TK102, nhưng tail vẫn là TK101
lần 3: tail.next = TK103  -> ghi đè liên kết tới TK102

head -> [TK101] -> [TK103] -> None        tail -> [TK101]       _size = 3
        [TK102] không còn nút nào trỏ tới (bị bỏ rơi)
```
TK102 mất vì `tail` đứng yên ở TK101 nên lần enqueue thứ ba ghi đè `TK101.next`. `_size` vẫn tăng nên báo 3 trong khi chuỗi chỉ có 2 nút: lần dequeue thứ ba gặp `head = None` và báo "hàng đợi rỗng" dù `size()` > 0.

## 2. Sửa enqueue và peek

```python
else:
    self.tail.next = node
    self.tail = node        # thêm: tail dời sang nút mới
```
Sau khi sửa, `peek` còn trả `self.tail.value` tức đơn **vừa vào** (cuối hàng), không phải đơn đầu hàng. Sửa thành `return self.head.value`.

## 3. Chạy tay "hàng rỗng rồi thêm 2 đơn"

Sau khi sửa `enqueue` và `peek` nhưng chưa sửa `dequeue`, lấy TK103 (nút cuối):
```
head = None, tail -> [TK103] (treo, nút đã lấy ra)    _size = 0
```
`enqueue(TK104)`: `tail` không phải `None` nên chạy nhánh `else`: `tail.next = TK104` (gắn vào nút TK103 đã bị bỏ) và `head` vẫn `None`. TK104 nằm ngoài hàng, nên `dequeue` báo rỗng dù `size()` = 1.

## 4. Sửa dequeue

```python
self.head = self.head.next
if self.head is None:    # vừa lấy nút cuối
    self.tail = None
```
`enqueue` dùng `tail is None` để nhận biết hàng rỗng, nên `tail` phải về `None` đúng lúc hàng rỗng. Nếu quên, `enqueue` tưởng hàng còn đơn và không gán `head`. Cặp `head`/`tail` phải luôn cùng rỗng hoặc cùng không rỗng.

## 5. Big-O

| Thao tác | Thời gian |
|---|---|
| `enqueue` | O(1) |
| `dequeue` | O(1) |
| `peek` | O(1) |
| `size` | O(1) |

Nếu không có `tail`, `enqueue` phải đi từ head tới nút cuối: **O(n)**.

## 6. Bốn bộ dữ liệu thử (có trong `test_hang_dong_goi.py`)

| Dữ liệu | Mong đợi |
|---|---|
| hàng 1 đơn: enqueue A, dequeue | trả A; head = tail = None; size 0 |
| lấy hết rồi thêm lại: TK101, TK102, lấy hết, thêm TK104, TK105 | peek = TK104; lấy ra TK104, TK105; size 0 |
| peek khi rỗng (và dequeue khi rỗng) | `IndexError("hàng đợi rỗng")` |
| xen kẽ: enqueue A, B; dequeue; enqueue C | dequeue = A; peek = B; tail = C; sau đó ra B, C |

## 7. Vì sao test kiểm tra `q.tail is None` ngay sau khi lấy hết

Lúc đó `dequeue` trả giá trị vẫn đúng và `size()` vẫn đúng, nên chỉ kiểm tra giá trị sẽ không thấy lỗi. Lỗi nằm ở trạng thái ngầm: `tail` còn treo ở nút đã lấy, và chỉ hiện ra ở lần `enqueue` kế tiếp (đơn mới gắn sai chỗ). Kiểm tra `tail is None` bắt lỗi ngay tại nguồn, không đợi tới lần thêm sau.

## 8. Kiểm tra

`python hang_dong_goi.py` in đúng 3 dòng của đề; `pytest -q`: 4 test xanh.
