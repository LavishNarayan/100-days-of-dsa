"""
Problem: Word Ladder (LeetCode #127)
Difficulty: Hard
Topic: Graphs, BFS

Return the number of words in the shortest transformation sequence from
`begin_word` to `end_word`, changing one letter at a time using `word_list`.

Approach:
Group words by wildcard patterns (e.g., `h*t`) and run BFS from `begin_word`
to find the shortest path length to `end_word`.

Time Complexity: O(N * L^2), where N is word count and L is word length
Space Complexity: O(N * L^2)
"""

from collections import defaultdict, deque
from typing import List


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    if end_word not in word_list:
        return 0

    patterns = defaultdict(list)
    for word in word_list:
        for i in range(len(word)):
            patterns[word[:i] + "*" + word[i + 1 :]].append(word)

    q = deque([(begin_word, 1)])
    visited = {begin_word}

    while q:
        word, length = q.popleft()
        if word == end_word:
            return length
        for i in range(len(word)):
            pat = word[:i] + "*" + word[i + 1 :]
            for neighbor in patterns[pat]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append((neighbor, length + 1))
            patterns[pat].clear()
    return 0


if __name__ == "__main__":
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    print("All test cases passed!")
