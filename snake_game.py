import sys
import pygame
from settings import Settings
from snake import Snake
from food import Food


class SnakeGame:
    """Classe principal para gerir o jogo Snake."""

    def __init__(self):
        """Inicializar o jogo e criar os recursos."""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Snake Game")

        self.background = self._build_background()

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.game_over_font = pygame.font.SysFont(None, 64)

        self.snake = Snake(self)
        self.food = Food(self)
        self.food.respawn(self.snake.segments)

        self.score = 0
        self.game_over = False

    def _build_background(self):
        """Montar o fundo: moldura verde-escura + tabuleiro 12x6 alinhado à grelha."""
        st = self.settings
        img = pygame.image.load(st.screen_background_img).convert()

        background = pygame.Surface((st.screen_width, st.screen_height))
        background.fill(img.get_at((5, 5)))  # cor da moldura da própria imagem

        board = img.subsurface(pygame.Rect(st.board_img_crop)).copy()
        board = pygame.transform.smoothscale(board, (st.board_width, st.board_height))
        background.blit(board, (st.board_x, st.board_y))
        return background

    def run_game(self):
        """Iniciar o ciclo principal do jogo."""
        while True:
            self._check_events()
            if not self.game_over:
                self._update_game()
            self._update_screen()
            self.clock.tick(self.settings.fps)

    def _check_events(self):
        """Responder a eventos do teclado e da janela."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

    def _check_keydown_events(self, event):
        """Responder a pressionamentos de teclas."""
        if event.key == pygame.K_q:
            sys.exit()
        elif event.key in (pygame.K_UP, pygame.K_w):
            self.snake.change_direction((0, -1))
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.snake.change_direction((0, 1))
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.snake.change_direction((-1, 0))
        elif event.key in (pygame.K_RIGHT, pygame.K_d):
            self.snake.change_direction((1, 0))
        elif event.key == pygame.K_r and self.game_over:
            self._restart_game()

    def _update_game(self):
        """Atualizar o estado da cobra e verificar colisão com a comida."""
        if not self.snake.update():
            self.game_over = True
            return

        if self.snake.segments[0].colliderect(self.food.rect):
            self.snake.grow()
            self.score += 1
            self.food.respawn(self.snake.segments)

    def _restart_game(self):
        """Reiniciar o jogo."""
        self.score = 0
        self.game_over = False
        self.snake.reset()
        self.food.respawn(self.snake.segments)

    def _update_screen(self):
        """Atualizar as imagens no ecrã."""
        self.screen.blit(self.background, (0, 0))
        self.food.blitme()
        self.snake.blitme()

        score_surf = self.font.render(f"Pontos: {self.score}", True, self.settings.text_color)
        self.screen.blit(score_surf, (self.settings.board_x, 35))

        if self.game_over:
            over_surf = self.game_over_font.render("GAME OVER", True, (255, 80, 80))
            restart_surf = self.font.render(
                "Pressiona R para recomeçar ou Q para sair", True, self.settings.text_color
            )
            over_rect = over_surf.get_rect(
                center=(self.settings.screen_width // 2, self.settings.screen_height // 2 - 25)
            )
            restart_rect = restart_surf.get_rect(
                center=(self.settings.screen_width // 2, self.settings.screen_height // 2 + 25)
            )
            self.screen.blit(over_surf, over_rect)
            self.screen.blit(restart_surf, restart_rect)

        pygame.display.flip()


if __name__ == "__main__":
    game = SnakeGame()
    game.run_game()
