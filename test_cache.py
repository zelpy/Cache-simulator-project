'''
from cache.cache_simulator import CacheSimulator

# Create a small direct-mapped cache
simulator = CacheSimulator(
    cache_capacity=16,
    block_size=4,
    associativity="direct",
    replacement_policy="LRU"
)

# Memory addresses to test
addresses = [0, 4, 0, 8, 4, 16]

# Expected results
expected = ["MISS", "MISS", "HIT", "MISS", "HIT", "MISS"]

print("CACHE CORRECTNESS TEST")
print("----------------------")

for address, expected_result in zip(addresses, expected):

    result = simulator.access(address)

    print(
        f"Address: {address:2} | "
        f"Actual: {result:4} | "
        f"Expected: {expected_result}"
    )

    assert result == expected_result

stats = simulator.get_statistics()

print("\\nFINAL STATISTICS")
print("----------------")
print(stats)

assert stats["total_accesses"] == 6
assert stats["hits"] == 2
assert stats["misses"] == 4

print("\\nALL TESTS PASSED!")
'''

'''
from cache.cache_simulator import CacheSimulator

addresses = [0, 16, 0]

configurations = [
    ("Direct Mapped", "direct"),
    ("2-Way Set Associative", 2)
]

for name, associativity in configurations:

    print("\n==============================")
    print(name)
    print("==============================")

    simulator = CacheSimulator(
        cache_capacity=16,
        block_size=4,
        associativity=associativity,
        replacement_policy="LRU"
    )

    for address in addresses:
        result = simulator.access(address)
        print(f"Address: {address} -> {result}")

    print("Statistics:", simulator.get_statistics())
'''


#test 3
'''
from cache.cache_simulator import CacheSimulator

addresses = [0, 64, 0, 128, 64]

for policy in ["LRU", "FIFO", "RANDOM"]:

    print("\n==============================")
    print("REPLACEMENT POLICY:", policy)
    print("==============================")

    simulator = CacheSimulator(
        cache_capacity=64,
        block_size=4,
        associativity=2,
        replacement_policy=policy
    )

    for address in addresses:
        result = simulator.access(address)
        print(f"Address: {address:3} -> {result}")

    print("Statistics:", simulator.get_statistics())
'''
'''

#TESTB 4

from cache.cache_simulator import CacheSimulator

# Create a 2-way set-associative cache
simulator = CacheSimulator(
    cache_capacity=64,
    block_size=4,
    associativity=2,
    replacement_policy="LRU"
)

# Memory access sequence
addresses = [0, 64, 0, 128, 64]

print("LRU REPLACEMENT TEST")
print("--------------------")

for address in addresses:
    result = simulator.access(address)
    print(f"Address: {address:3} -> {result}")

print("\nFINAL STATISTICS")
print("----------------")

stats = simulator.get_statistics()
print(stats)

# Verify expected results
expected = ["MISS", "MISS", "HIT", "MISS", "MISS"]

assert stats["total_accesses"] == 5
assert stats["hits"] == 1
assert stats["misses"] == 4

print("\nALL LRU TESTS PASSED!")





from cache.cache_simulator import CacheSimulator

def test_basic_cache():

    simulator = CacheSimulator(
        cache_capacity=16,
        block_size=4,
        associativity="direct",
        replacement_policy="LRU"
    )

    addresses = [0, 4, 0, 8, 4, 16]
    expected = ["MISS", "MISS", "HIT", "MISS", "HIT", "MISS"]

    for address, expected_result in zip(addresses, expected):
        result = simulator.access(address)
        assert result == expected_result

    stats = simulator.get_statistics()

    assert stats["total_accesses"] == 6
    assert stats["hits"] == 2
    assert stats["misses"] == 4

    print("Basic cache test PASSED!")

def test_associativity():

    addresses = [0, 16, 0]

    direct = CacheSimulator(16, 4, "direct", "LRU")
    two_way = CacheSimulator(16, 4, 2, "LRU")

    direct_results = [direct.access(a) for a in addresses]
    two_way_results = [two_way.access(a) for a in addresses]

    assert direct_results == ["MISS", "MISS", "MISS"]
    assert two_way_results == ["MISS", "MISS", "HIT"]

    print("Associativity test PASSED!")

def test_replacement():

    addresses = [0, 64, 0, 128, 64]

    expected_results = {
        "LRU": ["MISS", "MISS", "HIT", "MISS", "MISS"],
        "FIFO": ["MISS", "MISS", "HIT", "MISS", "HIT"]
    }

    for policy, expected in expected_results.items():

        simulator = CacheSimulator(
            cache_capacity=64,
            block_size=4,
            associativity=2,
            replacement_policy=policy
        )

        results = [simulator.access(a) for a in addresses]

        assert results == expected

    # Random must always produce valid HIT/MISS results.
    simulator = CacheSimulator(64, 4, 2, "RANDOM")

    results = [simulator.access(a) for a in addresses]

    assert all(result in ["HIT", "MISS"] for result in results)

    print("Replacement policy test PASSED!")

if __name__ == "__main__":

    test_basic_cache()
    test_associativity()
    test_replacement()

    print("\nALL CACHE TESTS PASSED!")
    '''



from cache.cache_simulator import CacheSimulator


def test_basic_cache():

    simulator = CacheSimulator(
        cache_capacity=16,
        block_size=4,
        associativity="direct",
        replacement_policy="LRU"
    )

    addresses = [0, 4, 0, 8, 4, 16]
    expected = ["MISS", "MISS", "HIT", "MISS", "HIT", "MISS"]

    results = [simulator.access(a) for a in addresses]

    assert results == expected

    stats = simulator.get_statistics()

    assert stats["total_accesses"] == 6
    assert stats["hits"] == 2
    assert stats["misses"] == 4

    print("Basic cache test PASSED!")


def test_associativity():

    addresses = [0, 16, 0]

    direct = CacheSimulator(16, 4, "direct", "LRU")
    two_way = CacheSimulator(16, 4, 2, "LRU")

    direct_results = [direct.access(a) for a in addresses]
    two_way_results = [two_way.access(a) for a in addresses]

    assert direct_results == ["MISS", "MISS", "MISS"]
    assert two_way_results == ["MISS", "MISS", "HIT"]

    print("Associativity test PASSED!")


def test_replacement():

    addresses = [0, 64, 0, 128, 64]

    expected_results = {
        "LRU": ["MISS", "MISS", "HIT", "MISS", "MISS"],
        "FIFO": ["MISS", "MISS", "HIT", "MISS", "HIT"]
    }

    for policy, expected in expected_results.items():

        simulator = CacheSimulator(64, 4, 2, policy)

        results = [simulator.access(a) for a in addresses]

        assert results == expected

    simulator = CacheSimulator(64, 4, 2, "RANDOM")

    results = [simulator.access(a) for a in addresses]

    assert all(result in ["HIT", "MISS"] for result in results)

    print("Replacement policy test PASSED!")


if __name__ == "__main__":

    test_basic_cache()
    test_associativity()
    test_replacement()

    print("\nALL CACHE TESTS PASSED!")
