from .base_handler import Handler


class PapelHandler(Handler):
    def handle(self, player, computer):
        if player == "papel" and computer == "piedra":
            return "Ganaste"
        elif player == "papel" and computer == "tijeras":
            return "Perdiste"

        elif player == computer:
            return "Empate"

        return super().handle(player, computer)
