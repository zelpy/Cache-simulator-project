
from cache.cache_simulator import CacheSimulator

addresses = [0, 64, 0, 128, 64]

print("CACHE REPLACEMENT POLICY TEST")
print("=============================")

for policy in ["LRU", "FIFO", "RANDOM"]:

    print("\nReplacement Policy:", policy)
    print("-" * 35)

    simulator = CacheSimulator(
        cache_capacity=64,
        block_size=4,
        associativity=2,
        replacement_policy=policy
    )

    results = []

    for address in addresses:
        result = simulator.access(address)
        results.append(result)
        print(f"Address: {address:3} -> {result}")

    stats = simulator.get_statistics()

    print("Statistics:", stats)

    assert stats["total_accesses"] == 5
    assert stats["hits"] + stats["misses"] == 5

    if policy == "LRU":
        assert results == ["MISS", "MISS", "HIT", "MISS", "MISS"]

    elif policy == "FIFO":
        assert results == ["MISS", "MISS", "HIT", "MISS", "HIT"]

    print(policy, "TEST PASSED!")

print("\nALL REPLACEMENT TESTS PASSED!")
