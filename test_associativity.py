
from cache.cache_simulator import CacheSimulator


# Same memory addresses for all cache configurations
addresses = [0, 16, 0, 32, 16]
configurations = [
    ("Direct Mapped", "direct"),
    ("2-Way Set Associative", 2),
    ("Fully Associative", "fully")
]

print("CACHE ASSOCIATIVITY TEST")
print("========================")

for name, associativity in configurations:

    print("\n" + name)
    print("-" * 35)

    simulator = CacheSimulator(
        cache_capacity=16,
        block_size=4,
        associativity=associativity,
        replacement_policy="LRU"
    )

    results = []

    for address in addresses:
        result = simulator.access(address)
        results.append(result)

        print(f"Address: {address:3} -> {result}")

    stats = simulator.get_statistics()

    print("\nStatistics:", stats)

    assert stats["total_accesses"] == 5
    assert stats["hits"] + stats["misses"] == 5

    if associativity == "direct":
        assert stats["hits"] == 0

    elif associativity == 2:
        assert stats["hits"] == 1

    elif associativity == "fully":
        assert stats["hits"] == 2

    print("Test PASSED!")

print("\nALL ASSOCIATIVITY TESTS PASSED!")
