class Handler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, player, computer):
        if self.next_handler:
            return self.next_handler.handle(player, computer)

        return "Empate"


from .piedra_handler import PiedraHandler
from .papel_handler import PapelHandler
from .tijeras_handler import TijerasHandler


def build_chain():
    tijeras = TijerasHandler()
    papel = PapelHandler(next_handler=tijeras)
    piedra = PiedraHandler(next_handler=papel)

    return piedra
