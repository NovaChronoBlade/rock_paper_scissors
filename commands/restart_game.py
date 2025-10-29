from .base_command import Command


class RestartGameCommand(Command):
    def __init__(self, game):
        self.game = game

    def execute(self):
        self.game.restart()
