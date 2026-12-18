# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_items_v1(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` (danh sách mã SKU) | `bool` (`True` nếu hai giỏ có cùng các mã với đúng số lần xuất hiện, `False` nếu ngược lại) | Bẫy 1 (khác thứ tự): `True`. Bẫy 2 (cùng mã khác số lần): `False`. Bẫy 3 (cả hai rỗng): `True`; khác độ dài: `False`. Bẫy 4: giữ nguyên `cart_a`, `cart_b`. Bẫy 5 (3000 món gần xếp): `True`/`False` trong vài ms. |
| `same_items_v2(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` (danh sách mã SKU) | `bool` (`True` nếu hai giỏ khớp hoàn toàn về tập món và số lần, `False` nếu ngược lại) | Giống hệt `same_items_v1` về giá trị trả về trên mọi bẫy; chỉ khác thuật toán bên trong (chậm hơn ở Bẫy 5). |
| `compare_carts(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` (danh sách mã SKU ứng dụng và web) | `str`: `"Khớp {n} món"` hoặc `"Lệch món: cần đồng bộ lại"` hoặc `"Lệch số món: ứng dụng {len_a}, web {len_b}"` | Bẫy 1: `"Khớp {n} món"`. Bẫy 2: `"Lệch món: cần đồng bộ lại"`. Bẫy 3: `([], [])` -> `"Khớp 0 món"`; khác độ dài -> `"Lệch số món: ứng dụng {len_a}, web {len_b}"`. Bẫy 4: không sửa hai giỏ. Bẫy 5: 20 lần gọi với 3000 món xong dưới 1 giây. |

## 2. Giải pháp 1: Insertion Sort trên bản sao + So sánh từng cặp

- **Ý tưởng:** Kiểm tra độ dài hai giỏ trước; nếu khác nhau thì trả về `False` ngay. Nếu bằng nhau, tạo bản sao của hai giỏ rồi sắp xếp tăng dần từng bản sao bằng **Insertion Sort** (Sắp xếp chèn), sau đó duyệt song song từng cặp phần tử ở hai bản sao để kiểm tra xem chúng có giống hệt nhau không.
- **Minh họa trên ví dụ kịch bản:**
  - `app = ['SKU203', 'SKU101', 'SKU101', 'SKU450', 'SKU377']` -> bản sao sau Insertion Sort: `['SKU101', 'SKU101', 'SKU203', 'SKU377', 'SKU450']`.
  - `web = ['SKU101', 'SKU377', 'SKU203', 'SKU450', 'SKU101']` -> bản sao sau Insertion Sort: `['SKU101', 'SKU101', 'SKU203', 'SKU377', 'SKU450']`.
  - So sánh từng vị trí `0..4`: tất cả đều khớp -> `True`.
- **Giải thuật từng bước:**
  - **B1:** Nếu `len(cart_a) != len(cart_b)`, trả về `False`.
  - **B2:** Tạo bản sao `a = cart_a[:]` và `b = cart_b[:]`.
  - **B3:** Sắp xếp `a` và `b` bằng Insertion Sort: với `i` từ `1` đến `n - 1`, lấy `key = arr[i]`, dịch các phần tử `arr[j] > key` sang phải, rồi chèn `key` vào đúng vị trí.
  - **B4:** Duyệt `i` từ `0` đến `n - 1`: nếu `a[i] != b[i]`, trả về `False`.
  - **B5:** Trả về `True`.
- **Lưu đồ:**

```mermaid
flowchart TD
    Start(["Bắt đầu same_items_v1(cart_a, cart_b)"]) --> CheckLen{"len(cart_a) != len(cart_b)?"}
    CheckLen -- Đúng --> RetFalse1(["Trả về False"])
    CheckLen -- Sai --> Copy["Tạo bản sao a = cart_a[:], b = cart_b[:]"]
    Copy --> SortA["Insertion Sort trên a"]
    SortA --> SortB["Insertion Sort trên b"]
    SortB --> LoopInit["i = 0"]
    LoopInit --> LoopCond{"i < len(a)?"}
    LoopCond -- Sai --> RetTrue(["Trả về True"])
    LoopCond -- Đúng --> Compare{"a[i] != b[i]?"}
    Compare -- Đúng --> RetFalse2(["Trả về False"])
    Compare -- Sai --> Inc["i = i + 1"]
    Inc --> LoopCond
```

## 3. Giải pháp 2: Selection Sort trên bản sao + So sánh từng cặp

- **Ý tưởng:** Tương tự giải pháp 1 ở bước kiểm tra độ dài và sao chép danh sách để không làm thay đổi giỏ gốc, nhưng sử dụng **Selection Sort** (Sắp xếp chọn) để sắp xếp tăng dần hai bản sao. Sau khi sắp xếp xong, duyệt từng chỉ số để đối chiếu từng cặp phần tử tương ứng.
- **Minh họa trên ví dụ kịch bản:**
  - `app = ['SKU203', 'SKU101', 'SKU101', 'SKU450', 'SKU377']` -> bản sao sau Selection Sort: `['SKU101', 'SKU101', 'SKU203', 'SKU377', 'SKU450']`.
  - `web = ['SKU101', 'SKU377', 'SKU203', 'SKU450', 'SKU101']` -> bản sao sau Selection Sort: `['SKU101', 'SKU101', 'SKU203', 'SKU377', 'SKU450']`.
  - So sánh từng vị trí `0..4`: tất cả đều khớp -> `True`.
- **Giải thuật từng bước:**
  - **B1:** Nếu `len(cart_a) != len(cart_b)`, trả về `False`.
  - **B2:** Tạo bản sao `a = cart_a[:]` và `b = cart_b[:]`.
  - **B3:** Sắp xếp `a` và `b` bằng Selection Sort: với `i` từ `0` đến `n - 2`, tìm chỉ số `min_idx` của phần tử nhỏ nhất trong đoạn `[i, n - 1]`, nếu `min_idx != i` thì hoán đổi `arr[i]` và `arr[min_idx]`.
  - **B4:** Duyệt `i` từ `0` đến `n - 1`: nếu `a[i] != b[i]`, trả về `False`.
  - **B5:** Trả về `True`.
- **Lưu đồ:**

```mermaid
flowchart TD
    Start(["Bắt đầu same_items_v2(cart_a, cart_b)"]) --> CheckLen{"len(cart_a) != len(cart_b)?"}
    CheckLen -- Đúng --> RetFalse1(["Trả về False"])
    CheckLen -- Sai --> Copy["Tạo bản sao a = cart_a[:], b = cart_b[:]"]
    Copy --> SortA["Selection Sort trên a"]
    SortA --> SortB["Selection Sort trên b"]
    SortB --> LoopInit["i = 0"]
    LoopInit --> LoopCond{"i < len(a)?"}
    LoopCond -- Sai --> RetTrue(["Trả về True"])
    LoopCond -- Đúng --> Compare{"a[i] != b[i]?"}
    Compare -- Đúng --> RetFalse2(["Trả về False"])
    Compare -- Sai --> Inc["i = i + 1"]
    Inc --> LoopCond
```

## 4. Số phép so sánh và số đo

Đo với `random.Random(42)` cho giỏ xáo trộn, và giỏ gần xếp (đổi chỗ 1 cặp kề nhau `b[10], b[11]`):

| Loại giỏ | n | Giải pháp 1 (Insertion Sort) | Giải pháp 2 (Selection Sort) |
|---|---|---|---|
| Gần xếp theo mã | 500 | 1.499 phép (0.21 ms) | 250.000 phép (14.05 ms) |
| Gần xếp theo mã | 1.000 | 2.999 phép (0.49 ms) | 1.000.000 phép (56.73 ms) |
| Gần xếp theo mã | 2.000 | 5.999 phép (0.83 ms) | 4.000.000 phép (222.23 ms) |
| Xáo trộn (seed 42) | 500 | 124.512 phép (12.44 ms) | 250.000 phép (14.88 ms) |
| Xáo trộn (seed 42) | 1.000 | 497.991 phép (46.30 ms) | 1.000.000 phép (59.02 ms) |
| Xáo trộn (seed 42) | 2.000 | 2.041.885 phép (529.14 ms) | 4.000.000 phép (598.25 ms) |

Phiên bản Python, máy đo: Python 3.11.9 | OS: Windows 10 | CPU: Intel64 Family 6 Model 154 Stepping 4, GenuineIntel.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Insertion Sort) | Giải pháp 2 (Selection Sort) |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất $O(n)$, xấu nhất $O(n^2)$ | Tốt nhất $O(n^2)$, xấu nhất $O(n^2)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ (bản sao hai giỏ) | $O(n)$ (bản sao hai giỏ) |
| Kết quả đo | Rất nhanh trên giỏ gần xếp (0.83 ms với $n=2000$); nhanh hơn giải pháp 2 trên cả giỏ xáo trộn | Chậm hơn rõ rệt trên giỏ gần xếp (222.23 ms với $n=2000$) và luôn thực hiện $n(n-1)$ phép so sánh cho 2 giỏ |
| Dễ đọc, dễ bảo trì | Dễ đọc, cấu trúc rõ ràng | Dễ đọc, cấu trúc rõ ràng |
| Phù hợp bối cảnh | Rất phù hợp vì giỏ sỉ gần như đã xếp theo mã | Không phù hợp cho giỏ lớn vì luôn tốn $O(n^2)$ |

## 6. Lựa chọn và lý do

- **Lựa chọn:** Chọn **Giải pháp 1 (Insertion Sort)** cho `compare_carts`.
- **Lý do:** Trong bối cảnh Lazada, phần lớn giỏ hàng lớn (giỏ sỉ vài nghìn món) **gần như đã xếp theo mã**. Insertion Sort đạt độ phức tạp $O(n)$ trên dữ liệu gần xếp, chỉ tốn ~0.83 ms cho $n=2000$ và dễ dàng vượt qua bài kiểm tra 20 lần gọi với 3.000 món trong dưới 1 giây. Trong khi đó Selection Sort luôn tốn $O(n^2)$ bất kể dữ liệu đã gần xếp hay chưa.
- **Nếu giỏ luôn xáo trộn, lựa chọn có đổi không?** Không đổi giữa hai giải pháp này, vì ngay cả trên giỏ xáo trộn ngẫu nhiên, Insertion Sort trung bình chỉ so sánh khoảng $\frac{n^2}{4}$ lần (ít hơn một nửa so với $\frac{n^2}{2}$ của Selection Sort) và thời gian chạy thực tế vẫn nhanh hơn (529.14 ms so với 598.25 ms ở $n=2000$). Tuy nhiên, nếu giỏ luôn xáo trộn và kích thước lớn, trong thực tế nên chuyển sang thuật toán $O(n \log n)$ như Merge Sort hoặc Quick Sort.

## 7. Chạy tay

Xét cặp giỏ ở dòng thứ hai của kịch bản:
`cart_a = ["SKU101", "SKU101", "SKU203"]`
`cart_b = ["SKU101", "SKU203", "SKU203"]`

### Giải pháp 1 (Insertion Sort)
- **Kiểm tra độ dài:** `len(cart_a) == len(cart_b) == 3`.
- **Sắp xếp bản sao `a`:** `["SKU101", "SKU101", "SKU203"]`
  - `i = 1`, `key = "SKU101"`: so sánh `"SKU101" > "SKU101"` (Sai, 1 phép) -> giữ nguyên.
  - `i = 2`, `key = "SKU203"`: so sánh `"SKU101" > "SKU203"` (Sai, 1 phép) -> giữ nguyên.
  - Kết quả `a = ["SKU101", "SKU101", "SKU203"]` (2 phép so sánh).
- **Sắp xếp bản sao `b`:** `["SKU101", "SKU203", "SKU203"]`
  - `i = 1`, `key = "SKU203"`: so sánh `"SKU101" > "SKU203"` (Sai, 1 phép) -> giữ nguyên.
  - `i = 2`, `key = "SKU203"`: so sánh `"SKU203" > "SKU203"` (Sai, 1 phép) -> giữ nguyên.
  - Kết quả `b = ["SKU101", "SKU203", "SKU203"]` (2 phép so sánh).
- **So sánh từng cặp:**
  - `i = 0`: `"SKU101" != "SKU101"` (Sai, 1 phép).
  - `i = 1`: `"SKU101" != "SKU203"` (Đúng, 1 phép) -> dừng ngay, trả về `False` -> `"Lệch món: cần đồng bộ lại"`.
- **Tổng số phép so sánh:** `2 + 2 + 2 = 6` phép.

### Giải pháp 2 (Selection Sort)
- **Kiểm tra độ dài:** `len(cart_a) == len(cart_b) == 3`.
- **Sắp xếp bản sao `a`:** `["SKU101", "SKU101", "SKU203"]`
  - `i = 0`: so sánh `j=1` (`"SKU101" < "SKU101"`), `j=2` (`"SKU203" < "SKU101"`) -> 2 phép.
  - `i = 1`: so sánh `j=2` (`"SKU203" < "SKU101"`) -> 1 phép.
  - Kết quả `a = ["SKU101", "SKU101", "SKU203"]` (3 phép so sánh).
- **Sắp xếp bản sao `b`:** `["SKU101", "SKU203", "SKU203"]`
  - `i = 0`: so sánh `j=1` (`"SKU203" < "SKU101"`), `j=2` (`"SKU203" < "SKU101"`) -> 2 phép.
  - `i = 1`: so sánh `j=2` (`"SKU203" < "SKU203"`) -> 1 phép.
  - Kết quả `b = ["SKU101", "SKU203", "SKU203"]` (3 phép so sánh).
- **So sánh từng cặp:**
  - `i = 0`: `"SKU101" != "SKU101"` (Sai, 1 phép).
  - `i = 1`: `"SKU101" != "SKU203"` (Đúng, 1 phép) -> dừng ngay, trả về `False` -> `"Lệch món: cần đồng bộ lại"`.
- **Tổng số phép so sánh:** `3 + 3 + 2 = 8` phép.
