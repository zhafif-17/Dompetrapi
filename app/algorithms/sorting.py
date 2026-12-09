def merge_sort(data, key_func=lambda x: x, descending=False):
    """Merge Sort rekursif. Kompleksitas: O(n log n) best/average/worst."""
    if len(data) <= 1:
        return list(data)

    mid = len(data) // 2
    left = merge_sort(data[:mid], key_func, descending)
    right = merge_sort(data[mid:], key_func, descending)

    return _merge(left, right, key_func, descending)


def _merge(left, right, key_func, descending):
    """Menggabungkan dua sub-list yang sudah terurut menjadi satu list terurut."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        left_val = key_func(left[i])
        right_val = key_func(right[j])

        take_left = (left_val <= right_val) if not descending else (left_val >= right_val)

        if take_left:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def insertion_sort(data, key_func=lambda x: x, descending=False):
    """Insertion Sort. Kompleksitas: Best O(n), Average/Worst O(n^2)."""
    arr = list(data)  # jangan mengubah data asli
    n = len(arr)

    for i in range(1, n):
        current = arr[i]
        current_val = key_func(current)
        j = i - 1

        if not descending:
            while j >= 0 and key_func(arr[j]) > current_val:
                arr[j + 1] = arr[j]
                j -= 1
        else:
            while j >= 0 and key_func(arr[j]) < current_val:
                arr[j + 1] = arr[j]
                j -= 1

        arr[j + 1] = current

    return arr
