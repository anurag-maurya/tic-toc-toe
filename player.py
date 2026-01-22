from playing_piece import PlayingPiece

class Player:
    def __init__(self, name: str, playing_piece: PlayingPiece):
        self.name = name
        self.playing_piece = playing_piece
    
    def get_piece(self):
        return self.playing_piece

