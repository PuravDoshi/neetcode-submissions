class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0
        queue = deque([])
        queue.append((beginWord, 1))
        while len(queue) != 0:
            word, level = queue.popleft()
            if word == endWord:
                return level
            for i in range(0, len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    new_word = word[:i] + ch + word[i+1:]
                    if new_word in wordSet:
                        queue.append((new_word, level+1))
                        wordSet.remove(new_word)
        return 0