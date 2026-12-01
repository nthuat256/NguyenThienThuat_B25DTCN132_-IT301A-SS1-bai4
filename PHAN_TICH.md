# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize(complexity)` | `complexity`: chuỗi `str` mô tả độ phức tạp | Một trong năm chuỗi thuộc `SUPPORTED` | Chuẩn hóa được các cách viết `" o(log N) "`, `"O( n log n )"`, `"O(n²)"`; trả về `None` với `"O(n^3)"`, `"O(2^n)"` hoặc kiểu dữ liệu không phải chuỗi |
| `estimate_steps(complexity, n)` | `complexity`: `str`; `n`: số nguyên | Số bước nguyên theo bảng: 1, `halvings(n)`, `n`, `n * halvings(n)` hoặc `n * n` | Luôn tối thiểu 1 bước, nên hai lớp log với `n = 1` trả về 1; trả về `None` nếu lớp không hỗ trợ hoặc `n <= 0) |
| `growth_ratio(complexity, n1, n2)` | `complexity`: `str`; `n1`, `n2`: số nguyên dương | `round(estimate_steps(complexity, n2) / estimate_steps(complexity, n1), 1)` | Trả về `None` nếu một trong hai ước lượng là `None`, ví dụ lớp không hỗ trợ hoặc một kích thước dữ liệu không dương |
| `fits_window(complexity, n, steps_per_second, seconds)` | `complexity`: `str`; `n`, `steps_per_second`, `seconds`: số | Chuỗi `"Kịp: ..."` nếu số bước cần không vượt quá số bước cho phép; ngược lại là `"Không kịp: ..."` | Lớp không hỗ trợ: thông báo giữ nguyên cách viết và bỏ khoảng trắng đầu/cuối; `n <= 0`: `"Số lượng dữ liệu phải lớn hơn 0."` |

Số bước cho phép được tính bằng `steps_per_second * seconds`. Khi không kịp, số bước vượt là số bước cần trừ số bước cho phép.

## 2. Các bước chuẩn hóa

Thứ tự xử lý trong `normalize`:

1. Kiểm tra đầu vào có phải chuỗi hay không; nếu không phải thì trả về `None`.
2. Xóa toàn bộ khoảng trắng bằng cách tách chuỗi rồi nối lại.
3. Chuyển chữ thành chữ thường để thống nhất `o`, `O`, `n`, `N`.
4. Thay ký tự `²` bằng `^2`.
5. Đối chiếu chuỗi đã chuẩn hóa với các khóa và trả về đúng dạng trong `SUPPORTED`; không khớp thì trả về `None`.

| Cách viết ban đầu | Sau bước 1: bỏ khoảng trắng | Sau bước 2: chữ thường | Sau bước 3: thay `²` | Kết quả chuẩn |
|---|---|---|---|---|
| `" o(log N) "` | `"o(logN)"` | `"o(logn)"` | `"o(logn)"` | `"O(log n)"` |
| `"O( n log n )"` | `"O(nlogn)"` | `"o(nlogn)"` | `"o(nlogn)"` | `"O(n log n)"` |
| `"O(n²)"` | `"O(n²)"` | `"o(n²)"` | `"o(n^2)"` | `"O(n^2)"` |

Trong mã, bước xóa khoảng trắng và chuyển chữ thường được thực hiện liền nhau; sau đó thay `²` và tra cứu trong bảng ánh xạ. Bảng ánh xạ giúp chỉ chấp nhận đúng năm lớp được hỗ trợ.

## 3. Mã giả của estimate_steps; vì sao dùng halvings

```text
Hàm estimate_steps(complexity, n):
    dạng_chuẩn = normalize(complexity)
    Nếu dạng_chuẩn không được hỗ trợ hoặc n <= 0:
        trả về None

    Nếu dạng_chuẩn là O(1):
        steps = 1
    Nếu dạng_chuẩn là O(log n):
        steps = halvings(n)
    Nếu dạng_chuẩn là O(n):
        steps = n
    Nếu dạng_chuẩn là O(n log n):
        steps = n * halvings(n)
    Nếu dạng_chuẩn là O(n^2):
        steps = n * n

    trả về giá trị lớn hơn giữa steps và 1
```

Dùng lại `halvings` vì đề bài quy định số bước của `O(log n)` là số lần chia đôi nguyên cho đến khi còn 1. Hàm này đã thể hiện đúng quy tắc đó, không cần tự tính logarit. Cách làm cũng tránh sai khác do số thực và không cần dùng `math.log`.

## 4. growth_ratio của O(n) và O(log n)

Với `O(n)`, số bước bằng chính `n`. Vì vậy:

`growth_ratio = n2 / n1`.

Khi dữ liệu tăng từ 1.000 lên 10.000, tỉ lệ là `10.000 / 1.000 = 10.0`.

Với `O(log n)`, số bước chỉ là số lần chia đôi dữ liệu. Khi `n` tăng gấp 10 lần, số lần chia đôi chỉ tăng từ 9 lên 13 trong ví dụ này. Tỉ lệ là `13 / 9 = 1.444...`, làm tròn một chữ số thành `1.4`. Do logarit tăng chậm hơn nhiều so với n, tỉ lệ này gần 1 hơn.

## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---|---|
| `halvings(n)` | `O(log n)` | Mỗi vòng lặp chia `n` cho 2, nên số vòng lặp tăng theo số lần chia đôi đến 1 |
| `estimate_steps(complexity, n)` | `O(log n)` trong trường hợp xấu nhất | Chuẩn hóa và tra cứu bảng có số thao tác cố định; trường hợp `O(log n)` và `O(n log n)` gọi `halvings`, mất `O(log n)`; các lớp còn lại chỉ tính trực tiếp |

Công cụ ước lượng `O(n^2)` với `n = 2.000.000` vẫn chạy tức thì vì nó không chạy thuật toán có hai vòng lặp lồng nhau. Nó chỉ thực hiện phép nhân `n * n` để tính ra số nguyên `4.000.000.000.000`. Python hỗ trợ số nguyên có độ lớn tùy ý nên phép tính không bị tràn số như kiểu số nguyên kích thước cố định. Do đó, số bước được ước lượng có thể rất lớn nhưng bản thân thao tác ước lượng chỉ cần một phép nhân.
