from app.algorithms.sorting import merge_sort, insertion_sort


def test_merge_sort_ascending():
    assert merge_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]


def test_merge_sort_descending():
    assert merge_sort([5, 2, 9, 1], descending=True) == [9, 5, 2, 1]


def test_merge_sort_empty():
    assert merge_sort([]) == []


def test_merge_sort_single_element():
    assert merge_sort([10]) == [10]


def test_merge_sort_duplicate_values():
    assert merge_sort([3, 1, 3, 2, 3]) == [1, 2, 3, 3, 3]


def test_insertion_sort_ascending():
    assert insertion_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]


def test_insertion_sort_descending():
    assert insertion_sort([5, 2, 9, 1], descending=True) == [9, 5, 2, 1]


def test_insertion_sort_empty():
    assert insertion_sort([]) == []


def test_insertion_sort_does_not_mutate_original():
    data = [3, 1, 2]
    result = insertion_sort(data)
    assert data == [3, 1, 2]
    assert result == [1, 2, 3]


def test_sort_with_key_func():
    data = [{'amount': 300}, {'amount': 100}, {'amount': 200}]
    result = merge_sort(data, key_func=lambda x: x['amount'])
    assert [d['amount'] for d in result] == [100, 200, 300]


def test_both_algorithms_agree_on_random_data():
    import random
    data = [random.randint(0, 50) for _ in range(30)]
    assert merge_sort(data) == insertion_sort(data)
