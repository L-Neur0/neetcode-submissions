class TrieNode:
    def __init__(self):
        self.children = {} 
        self.word = None  
    

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode() 

        # create the Trie 
        for word in words:
            node = root 
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode() 
                node = node.children[char]
            node.word = word 

        ROWS, COLS = len(board), len(board[0])
        res = [] 

        def dfs(r, c, node):
            # append to res if one word found, backtract then 

            if (r < 0 or c < 0 or r >= ROWS or c >= COLS):
                return 
            char = board[r][c]

            if char == "#" or char not in node.children:
                return 
            curr = node.children[char]
            if curr.word is not None:
                res.append(curr.word)
                curr.word = None 
            
            board[r][c] = '#'

            dfs(r - 1, c, curr)
            dfs(r + 1, c, curr)
            dfs(r , c - 1, curr)
            dfs(r , c + 1, curr)

            # backtrack 
            board[r][c] = char 

            # prune the trie for efficiency: iteratively prune while going back the recursion
            if not curr.children and curr.word is None:
                del node.children[char]

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root)

        return res



            