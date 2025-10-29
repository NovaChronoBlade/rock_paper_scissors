from .base_command import Command


class ChooseMoveCommand(Command):
    def __init__(self, game, move):
        self.game = game
        self.move = move

    def execute(self):
        self.game.player_move(self.move)
