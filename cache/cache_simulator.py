
import random


class CacheSimulator:

    def __init__(
        self,
        cache_capacity,
        block_size,
        associativity="direct",
        replacement_policy="LRU",
        seed=42
    ):

        self.cache_capacity = cache_capacity
        self.block_size = block_size
        self.associativity = associativity
        self.replacement_policy = replacement_policy.upper()

        # Calculate total cache lines
        if cache_capacity <= 0 or block_size <= 0:
            raise ValueError("Cache capacity and block size must be positive.")

        if cache_capacity % block_size != 0:
            raise ValueError("Cache capacity must be divisible by block size.")

        self.total_lines = cache_capacity // block_size

        # Determine number of ways
        if associativity == "direct":
            self.ways = 1

        elif associativity == "fully":
            self.ways = self.total_lines

        elif isinstance(associativity, int) and associativity > 0:
            self.ways = associativity

        else:
            raise ValueError("Invalid cache associativity.")

        if self.total_lines % self.ways != 0:
            raise ValueError("Cache lines must be divisible by associativity.")

        self.num_sets = self.total_lines // self.ways

        if self.replacement_policy not in ["LRU", "FIFO", "RANDOM"]:
            raise ValueError("Invalid replacement policy.")

        # Create empty cache sets
        self.cache = [
            [] for _ in range(self.num_sets)
        ]

        # Statistics
        self.total_accesses = 0
        self.hits = 0
        self.misses = 0

        # Used for LRU and FIFO tracking
        self.clock = 0

        # Fixed seed keeps RANDOM replacement results reproducible
        self.rng = random.Random(seed)

    def access(self, address, operation="R"):

        if not isinstance(address, int) or address < 0:
            raise ValueError("Address must be a non-negative integer.")

        operation = operation.upper()

        if operation not in ["R", "W"]:
            raise ValueError("Operation must be R or W.")

        self.total_accesses += 1
        self.clock += 1

        # Convert byte address into block number
        block_number = address // self.block_size

        # Calculate set index and tag
        set_index = block_number % self.num_sets
        tag = block_number // self.num_sets

        current_set = self.cache[set_index]

        # Check whether the block is already present
        for line in current_set:

            if line["tag"] == tag:

                self.hits += 1
                line["last_used"] = self.clock

                return "HIT"

        # Block was not found
        self.misses += 1

        # If the set has an empty space, insert the block
        if len(current_set) < self.ways:

            current_set.append({
                "tag": tag,
                "inserted": self.clock,
                "last_used": self.clock
            })

        else:
            # Cache set is full: replacement is required
            self.replace_block(current_set, tag)

        return "MISS"
    def replace_block(self, current_set, new_tag):
        if self.replacement_policy == "LRU":

            # Remove the least recently used block
            victim = min(
                current_set,
                key=lambda line: line["last_used"]
            )
        elif self.replacement_policy == "FIFO":

            # Remove the block inserted earliest
            victim = min(
                current_set,
                key=lambda line: line["inserted"]
            )
        else:
            # Randomly select a block
            victim = self.rng.choice(current_set)

        current_set.remove(victim)

        # Insert the new block
        current_set.append({
            "tag": new_tag,
            "inserted": self.clock,
            "last_used": self.clock
        })
    def get_statistics(self):
        if self.total_accesses == 0:
            hit_rate = 0
            miss_rate = 0
        else:
            hit_rate = self.hits / self.total_accesses
            miss_rate = self.misses / self.total_accesses
        return {
            "total_accesses": self.total_accesses,
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": hit_rate,
            "miss_rate": miss_rate
        }
