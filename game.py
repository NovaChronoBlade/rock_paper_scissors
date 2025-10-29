# game.py
import pygame
import random
import os
from handlers.base_handler import build_chain
from commands.choose_move import ChooseMoveCommand
from commands.restart_game import RestartGameCommand
from commands.exit_game import ExitGameCommand

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_GRAY = (220, 220, 220)


class Game:
    def __init__(self, width=800, height=600):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Piedra, Papel o Tijeras")
        self.clock = pygame.time.Clock()
        self.running = True

        # Fuente por defecto (None)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.title_font = pygame.font.Font(None, 48)

        # Estado del juego
        self.player_choice = None
        self.computer_choice = None
        self.result_text = "Elige: Piedra, Papel o Tijeras"
        self.game_started = False

        # Sistema de puntuación
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0

        # Construir la cadena de handlers (Chain of Responsibility)
        self.chain = build_chain()

        # Cargar assets
        self._load_assets()

        # Botones (rects)
        self.buttons = {}
        self._create_buttons()

    def _load_assets(self):
        """Cargar todas las imágenes necesarias"""
        try:
            # Cargar backgrounds
            self.bg_start = pygame.image.load(os.path.join("assets", "bg.png"))
            self.bg_start = pygame.transform.scale(
                self.bg_start, (self.width, self.height)
            )

            self.bg_game = pygame.image.load(os.path.join("assets", "bg_2.png"))
            self.bg_game = pygame.transform.scale(
                self.bg_game, (self.width, self.height)
            )

            # Cargar imágenes de movimientos
            self.img_piedra = pygame.image.load(os.path.join("assets", "piedra.png"))
            self.img_papel = pygame.image.load(os.path.join("assets", "papel.png"))
            self.img_tijeras = pygame.image.load(os.path.join("assets", "tijeras.png"))

            # Escalar imágenes de movimientos (tamaño mediano para botones)
            size = (100, 100)
            self.img_piedra = pygame.transform.scale(self.img_piedra, size)
            self.img_papel = pygame.transform.scale(self.img_papel, size)
            self.img_tijeras = pygame.transform.scale(self.img_tijeras, size)

            # Imágenes más grandes para mostrar la elección
            big_size = (150, 150)
            self.img_piedra_big = pygame.transform.scale(
                pygame.image.load(os.path.join("assets", "piedra.png")), big_size
            )
            self.img_papel_big = pygame.transform.scale(
                pygame.image.load(os.path.join("assets", "papel.png")), big_size
            )
            self.img_tijeras_big = pygame.transform.scale(
                pygame.image.load(os.path.join("assets", "tijeras.png")), big_size
            )

            self.assets_loaded = True
        except pygame.error as e:
            print(f"Error cargando assets: {e}")
            self.assets_loaded = False

    def _create_buttons(self):
        padding = 20
        btn_w = 120
        btn_h = 140  # Más alto para incluir imagen + texto
        x_center = self.width // 2
        y_start = 350

        # Tres botones de movimiento centrados
        moves = ["piedra", "papel", "tijeras"]
        for i, m in enumerate(moves):
            offset = (i - 1) * (btn_w + 20)
            rect = pygame.Rect(x_center - btn_w // 2 + offset, y_start, btn_w, btn_h)
            self.buttons[m] = rect

        # Reiniciar y salir
        self.buttons["reiniciar"] = pygame.Rect(50, self.height - 70, 140, 50)
        self.buttons["salir"] = pygame.Rect(self.width - 190, self.height - 70, 140, 50)

    def draw_button(self, rect, text, image=None):
        """Dibuja un botón con imagen opcional"""
        pygame.draw.rect(self.screen, LIGHT_GRAY, rect, border_radius=10)
        pygame.draw.rect(self.screen, BLACK, rect, 3, border_radius=10)

        if image and self.assets_loaded:
            # Centrar imagen en la parte superior del botón
            img_rect = image.get_rect(center=(rect.centerx, rect.top + 60))
            self.screen.blit(image, img_rect)
            # Texto debajo de la imagen
            label = self.small_font.render(text, True, BLACK)
            label_rect = label.get_rect(center=(rect.centerx, rect.bottom - 20))
        else:
            # Solo texto centrado
            label = self.font.render(text, True, BLACK)
            label_rect = label.get_rect(center=rect.center)

        self.screen.blit(label, label_rect)

    def get_move_image(self, move, big=False):
        """Obtiene la imagen correspondiente a un movimiento"""
        if not self.assets_loaded:
            return None

        if big:
            images = {
                "piedra": self.img_piedra_big,
                "papel": self.img_papel_big,
                "tijeras": self.img_tijeras_big,
            }
        else:
            images = {
                "piedra": self.img_piedra,
                "papel": self.img_papel,
                "tijeras": self.img_tijeras,
            }

        return images.get(move)

    def player_move(self, move):
        # Ejecutado por el command (patrón Command)
        self.player_choice = move
        self.computer_choice = random.choice(["piedra", "papel", "tijeras"])
        # Evaluar usando la chain (patrón Chain of Responsibility)
        self.result_text = self.chain.handle(self.player_choice, self.computer_choice)
        self.game_started = True

        # Actualizar puntuación
        if "Ganaste" in self.result_text:
            self.player_score += 1
        elif "Perdiste" in self.result_text:
            self.computer_score += 1
        elif "Empate" in self.result_text:
            self.ties += 1

    def restart(self):
        """Comando para reiniciar el juego"""
        self.player_choice = None
        self.computer_choice = None
        self.result_text = "Elige: Piedra, Papel o Tijeras"
        self.game_started = False
        # Reiniciar puntuación
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0

    def exit(self):
        """Comando para salir del juego"""
        self.running = False

    def handle_mouse_button(self, pos):
        # Revisa cada botón y ejecuta comandos (patrón Command)
        for key, rect in self.buttons.items():
            if rect.collidepoint(pos):
                if key in ["piedra", "papel", "tijeras"]:
                    cmd = ChooseMoveCommand(self, key)
                    cmd.execute()
                elif key == "reiniciar":
                    RestartGameCommand(self).execute()
                elif key == "salir":
                    ExitGameCommand(self).execute()

    def draw(self):
        # Dibujar background apropiado
        if self.assets_loaded:
            if self.game_started:
                self.screen.blit(self.bg_game, (0, 0))
            else:
                self.screen.blit(self.bg_start, (0, 0))
        else:
            self.screen.fill(WHITE)

        # Título con sombra
        title_text = "PIEDRA, PAPEL O TIJERAS"
        # Sombra
        title_shadow = self.title_font.render(title_text, True, BLACK)
        title_shadow_rect = title_shadow.get_rect(center=(self.width // 2 + 3, 53))
        self.screen.blit(title_shadow, title_shadow_rect)
        # Título
        title = self.title_font.render(title_text, True, WHITE)
        title_rect = title.get_rect(center=(self.width // 2, 50))
        self.screen.blit(title, title_rect)

        # Marcador de puntuación
        score_y = 100
        score_bg = pygame.Rect(self.width // 2 - 200, score_y, 400, 40)
        pygame.draw.rect(self.screen, (255, 255, 255, 220), score_bg, border_radius=8)
        pygame.draw.rect(self.screen, BLACK, score_bg, 2, border_radius=8)

        score_text = f"Jugador: {self.player_score}  •  Empates: {self.ties}  •  Computadora: {self.computer_score}"
        score_label = self.small_font.render(score_text, True, BLACK)
        score_rect = score_label.get_rect(center=(self.width // 2, score_y + 20))
        self.screen.blit(score_label, score_rect)

        # Mostrar elecciones si ya se jugó
        if self.player_choice and self.computer_choice:
            # Panel de resultados
            result_y = 165

            # Resultado con fondo
            result_bg = pygame.Rect(self.width // 2 - 200, result_y - 10, 400, 50)
            pygame.draw.rect(
                self.screen, (255, 255, 255, 200), result_bg, border_radius=10
            )
            pygame.draw.rect(self.screen, BLACK, result_bg, 3, border_radius=10)

            # Determinar color según resultado
            color = BLACK
            if "Ganaste" in self.result_text:
                color = (0, 180, 0)  # Verde
            elif "Perdiste" in self.result_text:
                color = (200, 0, 0)  # Rojo

            result_label = self.font.render(self.result_text, True, color)
            result_rect = result_label.get_rect(center=(self.width // 2, result_y + 15))
            self.screen.blit(result_label, result_rect)

            # Mostrar imágenes de elecciones
            choice_y = 240

            # Jugador (izquierda)
            player_img = self.get_move_image(self.player_choice, big=True)
            if player_img:
                player_img_rect = player_img.get_rect(
                    center=(self.width // 4, choice_y)
                )
                self.screen.blit(player_img, player_img_rect)

            p_label = self.small_font.render("TU ELECCIÓN", True, WHITE)
            p_label_bg = pygame.Rect(self.width // 4 - 70, choice_y - 100, 140, 30)
            pygame.draw.rect(self.screen, BLACK, p_label_bg, border_radius=5)
            self.screen.blit(p_label, (self.width // 4 - 65, choice_y - 95))

            # VS en el medio
            vs_label = self.title_font.render("VS", True, WHITE)
            vs_shadow = self.title_font.render("VS", True, BLACK)
            self.screen.blit(vs_shadow, (self.width // 2 - 28, choice_y - 22))
            self.screen.blit(vs_label, (self.width // 2 - 30, choice_y - 25))

            # Computadora (derecha)
            comp_img = self.get_move_image(self.computer_choice, big=True)
            if comp_img:
                comp_img_rect = comp_img.get_rect(
                    center=(3 * self.width // 4, choice_y)
                )
                self.screen.blit(comp_img, comp_img_rect)

            c_label = self.small_font.render("COMPUTADORA", True, WHITE)
            c_label_bg = pygame.Rect(3 * self.width // 4 - 70, choice_y - 100, 140, 30)
            pygame.draw.rect(self.screen, BLACK, c_label_bg, border_radius=5)
            self.screen.blit(c_label, (3 * self.width // 4 - 65, choice_y - 95))
        else:
            # Mensaje inicial
            msg = self.font.render(self.result_text, True, WHITE)
            msg_bg = pygame.Rect(self.width // 2 - 250, 195, 500, 60)
            pygame.draw.rect(self.screen, (0, 0, 0, 180), msg_bg, border_radius=10)
            pygame.draw.rect(self.screen, WHITE, msg_bg, 3, border_radius=10)
            msg_rect = msg.get_rect(center=(self.width // 2, 225))
            self.screen.blit(msg, msg_rect)

        # Botones de movimiento con imágenes
        for move in ["piedra", "papel", "tijeras"]:
            rect = self.buttons[move]
            text = move.capitalize()
            image = self.get_move_image(move)
            self.draw_button(rect, text, image)

        # Botones secundarios
        self.draw_button(self.buttons["reiniciar"], "Reiniciar")
        self.draw_button(self.buttons["salir"], "Salir")

        pygame.display.flip()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.handle_mouse_button(event.pos)

            self.draw()
            self.clock.tick(30)

        pygame.quit()
