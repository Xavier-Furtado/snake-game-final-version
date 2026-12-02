from collections import deque
import pygame


class Snake:
    """Uma classe para gerir a cobra."""

    def __init__(self, game):
        """Inicializar a cobra e definir a posição inicial."""
        self.screen = game.screen
        self.settings = game.settings
        size = self.settings.cell_size

        head_raw = pygame.image.load(self.settings.snake_head_img).convert_alpha()
        body_raw = pygame.image.load(self.settings.snake_body_img).convert_alpha()
        self.head_base = pygame.transform.smoothscale(head_raw, (size, size))
        self.body_image = pygame.transform.smoothscale(body_raw, (size, size))

        self.direction_queue = deque(maxlen=2)
        self.reset()

    def cell_to_rect(self, col, row):
        """Devolver um Rect centrado e alinhado à célula (col, row)."""
        s = self.settings
        size = s.cell_size
        cell_rect = pygame.Rect(
            s.board_x + col * size, s.board_y + row * size, size, size
        )
        rect = pygame.Rect(0, 0, size, size)
        rect.center = cell_rect.center
        return rect

    def reset(self):
        """Colocar a cobra na posição inicial centrada nas células."""
        start_col = self.settings.cols // 2
        start_row = self.settings.rows // 2

        self.segments = [
            self.cell_to_rect(start_col, start_row),
            self.cell_to_rect(start_col - 1, start_row),
            self.cell_to_rect(start_col - 2, start_row),
        ]
        self.prev_segments = [seg.copy() for seg in self.segments]
        self.direction = (1, 0)
        self.direction_queue.clear()
        self.grow_pending = False

    @staticmethod
    def _is_opposite(a, b):
        """Verificar se duas direções são opostas."""
        return a[0] + b[0] == 0 and a[1] + b[1] == 0

    def change_direction(self, new_dir):
        """Aceitar viragens em fila, mas nunca permitir inverter para trás."""
        reference_dir = self.direction_queue[-1] if self.direction_queue else self.direction

        # Ignorar a mesma direção da referência
        if new_dir == reference_dir:
            return
        # Ignorar o oposto da referência (última da fila)
        if self._is_opposite(new_dir, reference_dir):
            return
        # Ignorar o oposto da direção em que a cobra realmente vai
        if self._is_opposite(new_dir, self.direction):
            return

        self.direction_queue.append(new_dir)

    def update(self):
        """Avançar a posição lógica da cobra em uma célula."""
        self.prev_segments = [seg.copy() for seg in self.segments]

        while self.direction_queue:
            candidate = self.direction_queue.popleft()
            # Garante que nunca vira 180° diretamente contra a direção atual
            if not self._is_opposite(self.direction, candidate):
                self.direction = candidate
                break

        size = self.settings.cell_size
        head = self.segments[0]
        current_col = (head.centerx - self.settings.board_x) // size
        current_row = (head.centery - self.settings.board_y) // size

        new_col = current_col + self.direction[0]
        new_row = current_row + self.direction[1]

        if (
            new_col < 0
            or new_col >= self.settings.cols
            or new_row < 0
            or new_row >= self.settings.rows
        ):
            return False

        new_head = self.cell_to_rect(new_col, new_row)

        body_to_check = self.segments if self.grow_pending else self.segments[:-1]
        if any(new_head.colliderect(seg) for seg in body_to_check):
            return False

        self.segments.insert(0, new_head)

        if self.grow_pending:
            self.grow_pending = False
            if len(self.prev_segments) < len(self.segments):
                self.prev_segments.append(self.prev_segments[-1].copy())
        else:
            self.segments.pop()

        return True

    def grow(self):
        """Fazer a cobra crescer no próximo passo."""
        self.grow_pending = True

    def _get_rotated_head(self):
        """Rodar a imagem da cabeça conforme a direção atual."""
        dx, dy = self.direction
        if (dx, dy) == (1, 0):
            return self.head_base
        if (dx, dy) == (-1, 0):
            return pygame.transform.rotate(self.head_base, 180)
        if (dx, dy) == (0, -1):
            return pygame.transform.rotate(self.head_base, 90)
        if (dx, dy) == (0, 1):
            return pygame.transform.rotate(self.head_base, -90)
        return self.head_base

    def blitme(self, progress=1.0):
        """Desenhar a cobra interpolada suavemente entre o passo anterior e o atual."""
        progress = max(0.0, min(1.0, progress))
        head_img = self._get_rotated_head()

        for i, curr in enumerate(self.segments):
            prev = self.prev_segments[i] if i < len(self.prev_segments) else curr
            interp_x = prev.centerx + (curr.centerx - prev.centerx) * progress
            interp_y = prev.centery + (curr.centery - prev.centery) * progress

            img = head_img if i == 0 else self.body_image
            img_rect = img.get_rect(center=(round(interp_x), round(interp_y)))
            self.screen.blit(img, img_rect)
