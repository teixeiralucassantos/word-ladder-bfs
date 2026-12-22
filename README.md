# word-ladder-bfs

Finding the length of the shortest transformation sequence from a
start word to an end word, changing exactly one letter at a time
and passing only through words in a given dictionary, built
entirely from scratch via breadth-first search.

## Decisions worth knowing

- **Every word is a node in an implicit graph, with an edge
  between two words that differ in exactly one letter position** -
  BFS explores this graph outward from the start word one "ring"
  of one-letter-away words at a time, so the first time the end
  word is reached is guaranteed to be via the shortest possible
  path, since every edge has the same "cost" (one letter change).
- **Candidate neighbor words are generated, not looked up by
  scanning the dictionary** - every possible single-letter
  substitution at every position (26 letters x word length
  candidates) is tried and checked for dictionary membership via
  a set, which is faster than comparing the current word against
  every other dictionary word directly when the dictionary is
  large relative to the word length.
- **A `visited` set prevents revisiting words**, which both avoids
  infinite loops in a graph that may contain cycles and ensures
  each word's distance from the start is recorded only once, at
  the shortest distance BFS first discovers it at.

## Usage

```python
from word_ladder_bfs import shortest_transformation_length

shortest_transformation_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
# 5  (hit -> hot -> dot -> dog -> cog)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a word-puzzle-game
scenario, an unreachable-end-word case, a trivial start-equals-end
case, a single-letter-word chain, and 150 random small word
graphs matched against an independent brute-force BFS reference
that checks every dictionary word directly for a one-letter
difference instead of generating candidates.

- `test_many_random_word_graphs_match_an_independent_bfs` is the
  strongest available correctness check - confirming the
  optimized candidate-generation approach finds exactly the same
  shortest path length as the brute-force dictionary-scanning
  approach, across many random word graphs.

## Known limitations

- All words (the start word, end word, and every dictionary word)
  must have the same length; a word of a different length is
  simply never generated as a neighbor and so is effectively
  unreachable, without a dedicated validation error for mismatched
  lengths.
- Only returns the *length* of the shortest chain, not the chain
  itself; a caller wanting the actual sequence of words would need
  to additionally track a parent pointer for each word during the
  BFS, which this project does not implement.
