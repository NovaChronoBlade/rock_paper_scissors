from .base_command import Command


class ExitGameCommand(Command):
    def __init__(self, game):
        self.game = game

    def execute(self):
        self.game.exit()
