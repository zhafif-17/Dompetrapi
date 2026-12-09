from app.data_structures.hash_table import HashTable


def test_insert_and_get():
    ht = HashTable()
    ht.insert('makanan', 1000000)
    assert ht.get('makanan') == 1000000


def test_get_missing_key():
    ht = HashTable()
    assert ht.get('tidak_ada') is None
    assert ht.get('tidak_ada', 'default') == 'default'


def test_update_existing_key():
    ht = HashTable()
    ht.insert('transportasi', 500000)
    ht.update('transportasi', 750000)
    assert ht.get('transportasi') == 750000


def test_delete_key():
    ht = HashTable()
    ht.insert('hiburan', 300000)
    assert ht.delete('hiburan') is True
    assert ht.get('hiburan') is None


def test_delete_missing_key():
    ht = HashTable()
    assert ht.delete('tidak_ada') is False


def test_collision_handling():
    ht = HashTable(capacity=1)  # paksa semua key collide di bucket yang sama
    ht.insert('a', 1); ht.insert('b', 2); ht.insert('c', 3)
    assert ht.get('a') == 1 and ht.get('b') == 2 and ht.get('c') == 3
    assert ht.size() == 3


def test_resize_keeps_all_data():
    ht = HashTable(capacity=2)
    for i in range(20):
        ht.insert(f'key{i}', i)
    for i in range(20):
        assert ht.get(f'key{i}') == i


def test_contains():
    ht = HashTable()
    ht.insert('x', 1)
    assert ht.contains('x') is True
    assert ht.contains('y') is False
