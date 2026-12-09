def linear_search(data, keyword, key_func=lambda x: x):
    results = []
    comparisons = 0
    keyword_lower = str(keyword).lower().strip()

    for item in data:
        comparisons += 1
        value = str(key_func(item)).lower()
        if keyword_lower in value:
            results.append(item)

    return results, comparisons


def binary_search(sorted_data, target_id, key_func=lambda x: x):
    low = 0
    high = len(sorted_data) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        mid_value = key_func(sorted_data[mid])

        if mid_value == target_id:
            return sorted_data[mid], comparisons, mid
        elif mid_value < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return None, comparisons, -1
