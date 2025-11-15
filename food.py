import random
import pygame
from config import CELL_SIZE, GRID_WIDTH, GRID_HEIGHT, COLOR_FOOD


class Food:
    def __init__(self, snake_body):
        """
        snake_body : liste de positions (x, y) occupées par le serpent
        On place la nourriture à une position libre.
        """
        self.position = None
        self.respawn(snake_body)

    def respawn(self, snake_body):
        """
        Choisit une nouvelle position aléatoire sur la grille
        qui n'est pas occupée par le serpent.
        """
        # Toutes les cases possibles
        all_positions = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
        ]

        # On enlève les cases occupées par le serpent
        free_positions = [pos for pos in all_positions if pos not in snake_body]

        if not free_positions:
            # Plus de place : en pratique ça veut dire que tu as gagné la vie.
            # On pourrait lever une exception ou gérer un état spécial dans Game.
            self.position = None
            return

        self.position = random.choice(free_positions)

    def draw(self, surface):
        """
        Dessine la nourriture sur la surface Pygame.
        """
        if self.position is None:
            return  # au cas où plus de place

        x, y = self.position
        rect = pygame.Rect(
            x * CELL_SIZE,
            y * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE,
        )
        pygame.draw.rect(surface, COLOR_FOOD, rect)
