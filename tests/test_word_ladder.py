import random
from collections import deque

from word_ladder_bfs import shortest_transformation_length


def _differs_by_one(word_a, word_b):
    return len(word_a) == len(word_b) and sum(
        1 for a, b in zip(word_a, word_b) if a != b
    ) == 1


def _brute_force_bfs(start_word, end_word, dictionary):
    word_set = set(dictionary)
    if end_word not in word_set:
        return 0
    if start_word == end_word:
        return 1

    queue = deque([(start_word, 1)])
    visited = {start_word}

    while queue:
        word, length = queue.popleft()
        for candidate in word_set:
            if candidate not in visited and _differs_by_one(word, candidate):
                if candidate == end_word:
                    return length + 1
                visited.add(candidate)
                queue.append((candidate, length + 1))

    return 0


class TestShortestTransformationLength:
    def test_a_classic_five_step_example(self):
        dictionary = ["hot", "dot", "dog", "lot", "log", "cog"]
        assert shortest_transformation_length("hit", "cog", dictionary) == 5

    def test_the_end_word_not_in_the_dictionary_is_unreachable(self):
        dictionary = ["hot", "dot", "dog", "lot", "log"]
        assert shortest_transformation_length("hit", "cog", dictionary) == 0

    def test_a_single_letter_word_chain(self):
        assert shortest_transformation_length("a", "c", ["a", "b", "c"]) == 2

    def test_start_equal_to_end_is_a_chain_of_length_one(self):
        assert shortest_transformation_length("same", "same", ["same"]) == 1

    def test_no_path_exists_between_disconnected_words(self):
        dictionary = ["hot", "dot"]
        assert shortest_transformation_length("hit", "xyz", dictionary) == 0


class TestRandomStressAgainstBruteForceBfs:
    def test_many_random_word_graphs_match_an_independent_bfs(self):
        """The core correctness property: the optimized BFS,
        which generates neighbor candidates by trying every
        single-letter substitution rather than scanning the whole
        dictionary, must find exactly the same shortest path
        length as a brute-force BFS that instead checks every
        dictionary word directly for a one-letter difference,
        across many random small word graphs."""
        rng = random.Random(1)
        for _ in range(150):
            length = rng.randint(2, 4)
            vocab_size = rng.randint(3, 8)
            words = set()
            attempts = 0
            while len(words) < vocab_size and attempts < 100:
                words.add("".join(rng.choice("ab") for _ in range(length)))
                attempts += 1
            words = list(words)
            start_word = rng.choice(words)
            end_word = rng.choice(words)

            assert shortest_transformation_length(
                start_word, end_word, words
            ) == _brute_force_bfs(start_word, end_word, words)
