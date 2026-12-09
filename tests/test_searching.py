from app.algorithms.searching import linear_search, binary_search


def test_linear_search_found():
    data = ['Makan Siang', 'Bensin Motor', 'Beli Buku']
    results, comparisons = linear_search(data, 'bensin')
    assert results == ['Bensin Motor']
    assert comparisons == 3


def test_linear_search_not_found():
    data = ['Makan Siang', 'Bensin Motor']
    results, comparisons = linear_search(data, 'xyz')
    assert results == []
    assert comparisons == 2


def test_linear_search_empty_data():
    results, comparisons = linear_search([], 'apapun')
    assert results == []
    assert comparisons == 0


def test_linear_search_duplicate_values():
    data = ['Makan', 'Makan', 'Minum']
    results, comparisons = linear_search(data, 'makan')
    assert results == ['Makan', 'Makan']


def test_binary_search_found():
    data = [1, 3, 5, 7, 9, 11]
    result, comparisons, index = binary_search(data, 7)
    assert result == 7 and index == 3


def test_binary_search_not_found():
    data = [1, 3, 5, 7, 9]
    result, comparisons, index = binary_search(data, 4)
    assert result is None and index == -1


def test_binary_search_single_element():
    result, comparisons, index = binary_search([42], 42)
    assert result == 42 and comparisons == 1


def test_binary_search_empty_data():
    result, comparisons, index = binary_search([], 1)
    assert result is None and index == -1
