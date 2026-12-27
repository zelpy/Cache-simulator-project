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
