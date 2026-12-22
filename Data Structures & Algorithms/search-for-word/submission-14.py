class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()
        def backtrack(i, j, cur_word):
            
            if not cur_word:
                return True
            if i < 0 or j < 0 or i == len(board) or j == len(board[0]) or board[i][j] != cur_word[0] or (i, j) in visited:
                return False
            # print(visited)
            visited.add((i, j))
            if backtrack(i + 1, j, cur_word[1:]) or backtrack(i, j + 1, cur_word[1:]) or backtrack(i - 1, j, cur_word[1:]) or backtrack(i, j - 1, cur_word[1:]):
                return True
            else:
                visited.remove((i, j))
                return False

        for i in range(len(board)):
            for j in range(len(board[0])):
                if backtrack(i, j, word):
                    return True
        return False