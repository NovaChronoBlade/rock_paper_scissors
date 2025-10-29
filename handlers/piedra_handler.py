from .base_handler import Handler


class PiedraHandler(Handler):
    def handle(self, player, computer):
        if player == "piedra" and computer == "tijeras":
            return "Ganaste"
        elif player == "piedra" and computer == "papel":
            return "Perdiste"

        elif player == computer:
            return "Empate"

        return super().handle(player, computer)
