"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""


def _insertion_sort_copy(items):
    """Tạo bản sao và sắp xếp tăng dần bằng Insertion Sort.

    Độ phức tạp:
    - Thời gian: Tốt nhất O(n) khi gần như đã sắp xếp, xấu nhất O(n^2).
    - Bộ nhớ phụ: O(n) cho bản sao danh sách.
    """
    arr = items[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def _selection_sort_copy(items):
    """Tạo bản sao và sắp xếp tăng dần bằng Selection Sort.

    Độ phức tạp:
    - Thời gian: Luôn là O(n^2) trong mọi trường hợp.
    - Bộ nhớ phụ: O(n) cho bản sao danh sách.
    """
    arr = items[:]
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def _lists_equal(list_a, list_b):
    """So sánh từng phần tử của hai danh sách cùng độ dài."""
    for i in range(len(list_a)):
        if list_a[i] != list_b[i]:
            return False
    return True


def same_items_v1(cart_a, cart_b):
    """Giải pháp 1 (Insertion Sort): True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: Kiểm tra độ dài trước; nếu bằng nhau, tạo bản sao hai giỏ,
    sắp xếp bằng Insertion Sort rồi so sánh từng cặp phần tử.
    Độ phức tạp: Thời gian O(n) tốt nhất (gần xếp), O(n^2) xấu nhất; Bộ nhớ O(n).
    """
    if len(cart_a) != len(cart_b):
        return False
    sorted_a = _insertion_sort_copy(cart_a)
    sorted_b = _insertion_sort_copy(cart_b)
    return _lists_equal(sorted_a, sorted_b)


def same_items_v2(cart_a, cart_b):
    """Giải pháp 2 (Selection Sort): True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: Kiểm tra độ dài trước; nếu bằng nhau, tạo bản sao hai giỏ,
    sắp xếp bằng Selection Sort rồi so sánh từng cặp phần tử.
    Độ phức tạp: Thời gian O(n^2) mọi trường hợp; Bộ nhớ O(n).
    """
    if len(cart_a) != len(cart_b):
        return False
    sorted_a = _selection_sort_copy(cart_a)
    sorted_b = _selection_sort_copy(cart_b)
    return _lists_equal(sorted_a, sorted_b)


def compare_carts(cart_a, cart_b):
    """Dòng kết quả đối soát, dùng giải pháp đã chọn (Giải pháp 1 - Insertion Sort).

    Ý tưởng: Kiểm tra số món trước; nếu lệch độ dài trả về thông báo lệch số món,
    ngược lại dùng same_items_v1 để đối soát.
    Độ phức tạp: Thời gian O(1) nếu lệch độ dài, O(n) tốt nhất / O(n^2) xấu nhất; Bộ nhớ O(n).
    """
    len_a = len(cart_a)
    len_b = len(cart_b)
    if len_a != len_b:
        return f"Lệch số món: ứng dụng {len_a}, web {len_b}"
    if same_items_v1(cart_a, cart_b):
        return f"Khớp {len_a} món"
    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)
