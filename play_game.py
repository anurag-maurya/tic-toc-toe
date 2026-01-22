from player import Player
from playing_piece import PlayingPieceO, PlayingPieceX
from board import Board


if __name__ == "__main__":
    pieceX = PlayingPieceX()
    pieceO = PlayingPieceO()
    player1 = Player(str(input("Enter Player 1 name: ")), pieceX)
    player2 = Player(str(input("Enter Player 2 name: ")), pieceO)
    board = Board(3)
    board.printBoard()
    players = [player1, player2]
    
    while True:
        empty_spaces = board.getEmptyBlocks()
        if not empty_spaces:
            print("This match is draw!")
            print("Play again")
            break
        current_player = players.pop(0)
        print("Available spaces: ", empty_spaces)
        r,c = map(int, (input(f"{current_player.name}, it's your turn please enter: ")).replace(' ', '').split(","))
        if (r,c) not in empty_spaces:
            r,c = map(int, (input("Please enter value from empty space available: ")).replace(' ', '').split(","))
        board.addPiece(r,c,current_player.playing_piece)
        board.printBoard()
        winner = board.checkWinner()
        if winner[0]:
            winner_name = player1.name if winner[1].get_piece_type()==player1.playing_piece.get_piece_type() else player2.name
            print(f"WINNER! {winner_name} has won")
            print("Play again")
            break

        players.append(current_player)

