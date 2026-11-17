import pytest
from structures import HashTable


class SameHash:

    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 1

    def __eq__(self, other):
        return isinstance(other, SameHash) and self.value == other.value


def test_put_get_update_and_length():
    h = HashTable()
    h.put('a', 1)
    h.put('b', 2)
    h.put('a', 3)
    assert h.get('a') == 3 and h.get('b') == 2 and (len(h) == 2)


def test_collisions_are_resolved_by_separate_chaining():
    h = HashTable(2)
    keys = [SameHash(i) for i in range(6)]
    for i, k in enumerate(keys):
        h.put(k, i * i)
    assert [h.get(k) for k in keys] == [i * i for i in range(6)]


def test_rehash_preserves_all_items():
    h = HashTable(2)
    for i in range(50):
        h.put(i, str(i))
    assert len(h) == 50 and all((h.get(i) == str(i) for i in range(50)))


def test_missing_key_raises():
    with pytest.raises(KeyError):
        HashTable().get('missing')

@pytest.mark.parametrize('invalid_buckets', [0, -1, -10, 1.5, '4', None, True])
def test_invalid_bucket_count_is_rejected_at_construction(invalid_buckets):
    with pytest.raises(ValueError, match='buckets must be a positive integer'):
        HashTable(invalid_buckets)


def test_single_bucket_repeated_updates_and_rehash_preserve_values():
    h = HashTable(1)
    for i in range(30):
        h.put(f'key-{i}', i)
    for repeat in range(3):
        for i in range(30):
            h.put(f'key-{i}', (repeat + 1) * 100 + i)
        assert len(h) == 30
        assert [h.get(f'key-{i}') for i in range(30)] == [(repeat + 1) * 100 + i for i in range(30)]
    with pytest.raises(KeyError):
        h.get('not-present')
