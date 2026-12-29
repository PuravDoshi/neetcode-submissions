class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0
        
        count = 1
        queue = deque([])
        queue.append(beginWord)

        while len(queue) != 0:
            for n in range(len(queue)):
                word = queue.popleft()
                if word == endWord:
                    return count
                for i in range(len(word)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        temp = word[0:i] + ch + word[i+1:]
                        if temp in wordSet:
                            queue.append(temp)
                            wordSet.remove(temp)
            count = count + 1
        return 0