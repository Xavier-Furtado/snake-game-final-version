# Jogo da Cobra (jogo n.º 13)
# Nome: Xavier
# N.º: 13

"""Jogo da Cobra em Python com pygame.

Controlos: setas ou WASD para mudar de direção, R para recomeçar
(no ecrã de fim), ESC ou Q para sair.
"""
import sys

import pygame

from food import Food
from settings import Settings
from snake import Snake


class SnakeGame:
    """Classe principal para gerir o jogo Snake."""

    def __init__(self):
        """Inicializar o jogo e criar os recursos."""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Jogo da Cobra")

        self.background = self._build_background()

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.game_over_font = pygame.font.SysFont(None, 64)

        self.snake = Snake(self)
        self.food = Food(self)
        self.food.respawn(self.snake.segments)

        self.score = 0
        self.best_score = 0          # recorde da sessão
        self.game_over = False
        self.step_delay = self.settings.step_delay_start
        self.last_step = pygame.time.get_ticks()

    def _build_background(self):
        """Montar o fundo: moldura verde-escura + tabuleiro 18x12."""
        st = self.settings
        img = pygame.image.load(st.screen_background_img).convert()

        background = pygame.Surface((st.screen_width, st.screen_height))
        background.fill(img.get_at((5, 5)))  # cor da moldura da imagem

        board = img.subsurface(pygame.Rect(st.board_img_crop)).copy()
        board = pygame.transform.smoothscale(
            board, (st.board_width, st.board_height))
        background.blit(board, (st.board_x, st.board_y))
        return background

    def run_game(self):
        """Ciclo principal: eventos, atualização e desenho (60 FPS)."""
        while True:
            self._check_events()
            now = pygame.time.get_ticks()
            if not self.game_over and now - self.last_step >= self.step_delay:
                self.last_step = now
                self._update_game()
            self._update_screen()
            self.clock.tick(self.settings.fps)

    def _quit(self):
        """Terminar o programa sem erros."""
        pygame.quit()
        sys.exit()

    def _check_events(self):
        """Responder a eventos do teclado e da janela."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

    def _check_keydown_events(self, event):
        """Responder a pressionamentos de teclas."""
        if event.key in (pygame.K_ESCAPE, pygame.K_q):
            self._quit()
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
        """Mover a cobra e verificar colisão com a comida."""
        if not self.snake.update():
            self.game_over = True
            self.best_score = max(self.best_score, self.score)
            return

        if self.snake.segments[0].colliderect(self.food.rect):
            self.snake.grow()
            self.score += 1
            self.food.respawn(self.snake.segments)
            self._update_difficulty()

    def _update_difficulty(self):
        """Dificuldade progressiva: a cobra acelera a cada 5 pontos."""
        st = self.settings
        level = self.score // st.points_per_level
        self.step_delay = max(
            st.step_delay_min,
            st.step_delay_start - level * st.step_delay_decrease,
        )

    def _restart_game(self):
        """Reiniciar o jogo: repor pontos, velocidade, cobra e comida."""
        self.score = 0
        self.game_over = False
        self.step_delay = self.settings.step_delay_start
        self.snake.reset()
        self.food.respawn(self.snake.segments)
        self.last_step = pygame.time.get_ticks()

    def _draw_game_over(self):
        """Desenhar o ecrã de fim com a pontuação final."""
        st = self.settings
        center_x = st.screen_width // 2
        center_y = st.screen_height // 2

        overlay = pygame.Surface((st.board_width, st.board_height),
                                 pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (st.board_x, st.board_y))

        lines = [
            (self.game_over_font, "Fim de jogo", st.game_over_color, -70),
            (self.font, f"Pontuação final: {self.score}",
             st.text_color, -15),
            (self.font, f"Recorde: {self.best_score}", st.text_color, 20),
            (self.font, "Prime R para recomeçar ou ESC para sair",
             st.text_color, 65),
        ]
        for font, text, color, offset in lines:
            surf = font.render(text, True, color)
            rect = surf.get_rect(center=(center_x, center_y + offset))
            self.screen.blit(surf, rect)

    def _update_screen(self):
        """Desenhar tudo no ecrã."""
        st = self.settings
        self.screen.blit(self.background, (0, 0))
        self.food.blitme()

        # Progresso entre dois passos, para o movimento ser suave
        if self.game_over:
            progress = 1.0
        else:
            elapsed = pygame.time.get_ticks() - self.last_step
            progress = elapsed / self.step_delay
        self.snake.blitme(progress)

        score_surf = self.font.render(
            f"Pontos: {self.score}", True, st.text_color)
        self.screen.blit(score_surf, (st.board_x, 35))

        best_surf = self.font.render(
            f"Recorde: {max(self.best_score, self.score)}",
            True, st.text_color)
        best_rect = best_surf.get_rect(
            topright=(st.board_x + st.board_width, 35))
        self.screen.blit(best_surf, best_rect)

        if self.game_over:
            self._draw_game_over()

        pygame.display.flip()


if __name__ == "__main__":
    game = SnakeGame()
    game.run_game()
