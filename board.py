
from playing_piece import PlayingPiece

class Board:
    def __init__(self, size):
        self.size=size
        self.board = [[None for _ in range(size)] for _ in range(size)]

    def addPiece(self, r: int, c: int, piece: PlayingPiece):

        if self.board[r][c]!=None:
            return "This block is already occupied"
        self.board[r][c] = piece

    def getEmptyBlocks(self):
        empty_blocks = []
        n=self.size
        for r in range(n):
            for c in range(n):
                if self.board[r][c]==None:
                    empty_blocks.append((r,c))
        return empty_blocks
    
    def printBoard(self):
        n=self.size
        for r in range(n):
            for c in range(n):
                if self.board[r][c]==None:
                    print(' ', end="")
                else:
                    print(self.board[r][c].get_piece_type(), end="")
                print(" | ", end="") if c!=n-1 else print(" ")
    
    def checkWinner(self):
        board = self.board
        n = self.size
        corners = [(0, 0), (0, n-1), (n-1, 0), (n-1, n-1)]

        # check for 0,0
        for j in range(1, n):
            if board[0][0] == None or board[0][0]!=board[j][j]:
                break
            if j==n-1:
                return (True, board[0][0])
        
        # check for 0,n-1
        for j in range(1, n):
            if board[0][n-1] == None or board[0][n-1]!=board[j][n-1-j]:
                break
            if j==n-1:
                return (True, board[0][n-1])
        
        # check horizontal 
        for r in range(n):
            for c in range(1, n):
                if board[r][c]==None or board[r][c-1] != board[r][c]:
                    break
                if c == n-1:
                    return (True, board[r],[c])
        
        # check for vertical
        for c in range(n):
            for r in range(1, n):
                if board[r][c]==None or board[r-1][c] != board[r][c]:
                    break
                if r==n-1:
                    return (True, board[r],[c])
        return (False, '')
                

        


    