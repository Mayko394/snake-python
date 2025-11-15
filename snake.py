import pygame
from config import CELL_SIZE, COLOR_SNAKE

# Directions possibles (en cases de grille)
UP    = (0, -1)
DOWN  = (0, 1)
LEFT  = (-1, 0)
RIGHT = (1, 0)


class Snake:
    def __init__(self, start_pos, initial_length=3):
        """
        start_pos : tuple (x, y) = position de la tête au début
        initial_length : longueur de départ du serpent
        """

        # Direction actuelle et direction demandée (pour éviter le demi-tour instantané)
        self.direction = RIGHT
        self.next_direction = RIGHT

        # Corps = liste de tuples (x, y), la tête est à l'index 0
        self.body = [start_pos]

        # On étend le corps vers la gauche au début (juste un choix par défaut)
        x, y = start_pos
        for i in range(1, initial_length):
            self.body.append((x - i, y))

        # Nombre de cases de croissance à appliquer (quand il mange)
        self.grow_pending = 0

    # ---------- Direction ----------

    def set_direction(self, new_direction):
        """
        Change la direction du serpent, sauf si c'est l'opposé direct
        (pour éviter qu'il se retourne sur lui-même).
        """

        dx, dy = self.direction
        ndx, ndy = new_direction

        # Si la nouvelle direction est l'inverse de l'actuelle, on ignore
        if (ndx, ndy) == (-dx, -dy):
            return

        self.next_direction = new_direction

    # ---------- Mouvement ----------

    def move(self):
        """
        Fait avancer le serpent d'une case dans la direction courante.
        Gère aussi la croissance si grow_pending > 0.
        """

        # On applique la direction choisie via set_direction
        self.direction = self.next_direction

        head_x, head_y = self.body[0]
        dx, dy = self.direction

        new_head = (head_x + dx, head_y + dy)

        # On ajoute la nouvelle tête au début de la liste
        self.body.insert(0, new_head)

        # Si le serpent doit grandir, on ne retire pas la queue
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            # On enlève le dernier segment (la queue)
            self.body.pop()

    def grow(self, amount=1):
        """
        Ajoute 'amount' cases de croissance.
        (Chaque move utilisera 1 point de croissance pour ne pas retirer la queue.)
        """
        self.grow_pending += amount

    # ---------- Collisions / Infos ----------

    def get_head_position(self):
        """Retourne la position (x, y) de la tête."""
        return self.body[0]

    def check_self_collision(self):
        """
        Retourne True si la tête touche une partie du corps.
        La collision avec les murs sera gérée dans Game.
        """
        head = self.body[0]
        return head in self.body[1:]

    def occupies(self, position):
        """Retourne True si le serpent occupe cette position (x, y)."""
        return position in self.body

    # ---------- Reset ----------

    def reset(self, start_pos, initial_length=3):
        """
        Permet de réinitialiser le serpent (utile pour recommencer une partie).
        """
        self.direction = RIGHT
        self.next_direction = RIGHT

        self.body = [start_pos]
        x, y = start_pos
        for i in range(1, initial_length):
            self.body.append((x - i, y))

        self.grow_pending = 0

    # ---------- Dessin ----------

    def draw(self, surface):
        """
        Dessine le serpent sur la surface Pygame fournie.
        """
        for (x, y) in self.body:
            rect = pygame.Rect(
                x * CELL_SIZE,
                y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )
            pygame.draw.rect(surface, COLOR_SNAKE, rect)

