import pygame

from config import GRID_WIDTH, GRID_HEIGHT, WIDTH, HEIGHT
from snake import Snake, UP, DOWN, LEFT, RIGHT
from food import Food


class Game:
    def __init__(self):
        # Police pour afficher le score / texte
        self.font = pygame.font.SysFont("arial", 24, bold=True)
        self.big_font = pygame.font.SysFont("arial", 48, bold=True)

        self.reset()

    # ---------- Réinitialisation d'une partie ----------

    def reset(self):
        """
        (Re)lance une nouvelle partie.
        """
        start_pos = (GRID_WIDTH // 2, GRID_HEIGHT // 2)
        self.snake = Snake(start_pos=start_pos)
        self.food = Food(self.snake.body)
        self.score = 0
        self.state = "RUNNING"  # ou "GAME_OVER"

    # ---------- Gestion des entrées clavier ----------

    def handle_input(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                # Quand la partie tourne
                if self.state == "RUNNING":
                    if event.key == pygame.K_UP:
                        self.snake.set_direction(UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.set_direction(DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.set_direction(LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.set_direction(RIGHT)

                # Quand la partie est finie
                if self.state == "GAME_OVER":
                    # Touche R pour recommencer
                    if event.key == pygame.K_r:
                        self.reset()

    # ---------- Logique du jeu ----------

    def update(self):
        """
        Met à jour l'état du jeu (une "frame").
        """
        if self.state != "RUNNING":
            return

        # 1) Le serpent avance
        self.snake.move()
        head_x, head_y = self.snake.get_head_position()

        # 2) Collision avec les murs
        if (
            head_x < 0
            or head_x >= GRID_WIDTH
            or head_y < 0
            or head_y >= GRID_HEIGHT
        ):
            self.state = "GAME_OVER"
            return

        # 3) Collision avec son propre corps
        if self.snake.check_self_collision():
            self.state = "GAME_OVER"
            return

        # 4) Collision avec la nourriture (il mange)
        if self.food.position is not None and (head_x, head_y) == self.food.position:
            self.snake.grow()
            self.score += 1
            self.food.respawn(self.snake.body)

    # ---------- Affichage ----------

    def draw(self, surface):
        """
        Dessine tous les éléments du jeu.
        (Le fond peut être rempli dans main.py avec screen.fill(...)).
        """
        # Snake + nourriture
        self.snake.draw(surface)
        self.food.draw(surface)

        # Score en haut à gauche
        score_surf = self.font.render(f"Score : {self.score}", True, (255, 255, 255))
        surface.blit(score_surf, (10, 10))

        # Écran de game over
        if self.state == "GAME_OVER":
            text = self.big_font.render("GAME OVER", True, (255, 0, 0))
            text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
            surface.blit(text, text_rect)

            info = self.font.render("Appuie sur R pour recommencer", True, (255, 255, 255))
            info_rect = info.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
            surface.blit(info, info_rect)
