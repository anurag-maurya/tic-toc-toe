from abc import ABC, abstractmethod

class PlayingPiece(ABC):
    @abstractmethod
    def get_piece_type(self):
        pass


class PlayingPieceX(PlayingPiece):
    def get_piece_type(self):
        return "X"

class PlayingPieceO(PlayingPiece):
    def get_piece_type(self):
        return "O"


    