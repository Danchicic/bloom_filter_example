import math
from copy import copy
from typing import Iterator

import mmh3
from bitarray import bitarray
from faker import Faker
import threading

faker = Faker()


class _BloomFilter:
    def __init__(
            self,
            n: int,
            p: float = 0.01,
    ):
        """
        :param n: quantity of possible elements
        :param p: acceptable probability of mistake
        m - quantity of bits in the bitarray
        """
        self.main_seed = 52
        self.additional_seed = 812

        self.p = p
        self.m = math.ceil(-n * math.log(p)
                           /
                           (math.log(2) ** 2))

        self.k = math.ceil((self.m / n) * math.log(2))  # number of hash functions

        self.bitarray = bitarray(self.m)
        self.bitarray.setall(0)

    def _get_position_bit(self, item: str) -> Iterator[int]:
        """
        we use double hashing instead of k hash functions
        because with distant seeds, we get similar distribution
        proved in paper: "Less Hashing, Same Performance: Building a Better Bloom Filter"

        :param item: item which existing we want to check
        :return: index of positive bit in bitarray of length m
        """
        main_hash = mmh3.hash(item, self.main_seed)
        additional_hash = mmh3.hash(item, self.additional_seed)
        for i in range(self.k):
            uniq_hash = main_hash + i * additional_hash
            index_of_positive_bit = uniq_hash % self.m
            yield index_of_positive_bit

    def add(self, item: str) -> None:
        for position_bit in self._get_position_bit(item):
            self.bitarray[position_bit] = True

    def contains(self, item: str) -> bool:
        return all(self.bitarray[index] for index in self._get_position_bit(item))


BloomFilter: _BloomFilter = _BloomFilter(
    n=10 ** 6,  # e.g. we have 1 million of records
)


def __fill_bloom_part():
    for i in range(250_000):
        random_email = faker.email()
        if i == 1:
            print(random_email)

        BloomFilter.add(random_email)
    print("end filling")


def __fill_bloom_filter_with_random():
    threads = []
    for _ in range(4):
        thread = threading.Thread(target=__fill_bloom_part)
        threads.append(thread)

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()
