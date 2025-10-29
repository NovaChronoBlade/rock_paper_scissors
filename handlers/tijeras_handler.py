from .base_handler import Handler


class TijerasHandler(Handler):
    def handle(self, player, computer):
        if player == "tijeras" and computer == "papel":
            return "Ganaste"
        elif player == "tijeras" and computer == "piedra":
            return "Perdiste"

        elif player == computer:
            return "Empate"

        return super().handle(player, computer)
