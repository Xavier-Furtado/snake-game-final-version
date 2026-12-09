"""Configurações do jogo da Cobra."""


class Settings:
    """Uma classe para armazenar as configurações do jogo Snake."""

    def __init__(self):
        """Inicializar as configurações do jogo."""
        self.screen_width = 800
        self.screen_height = 640
        self.fps = 60  # imagens por segundo (clock.tick(60))

        # Grelha de 18x12 células de 40 px
        self.cell_size = 40
        self.cols = 18
        self.rows = 12

        # Posição do tabuleiro no ecrã (centrado na horizontal,
        # com espaço em cima para a pontuação)
        self.board_width = self.cols * self.cell_size    # 720
        self.board_height = self.rows * self.cell_size   # 480
        self.board_x = (self.screen_width - self.board_width) // 2
        self.board_y = 100

        # Zona da imagem fundo-cobra.png que contém os 18x12 quadrados
        # (x, y, largura, altura) em píxeis da imagem original
        self.board_img_crop = (40, 100, 720, 480)

        # Imagens (pasta assets)
        self.screen_background_img = "assets/fundo-cobra.png"
        self.snake_head_img = "assets/snake_head.png"
        self.snake_body_img = "assets/snake_body.png"
        self.food_img = "assets/apple.png"

        # Velocidade da cobra: tempo (ms) entre dois passos
        self.step_delay_start = 125   # equivale a 8 passos por segundo
        self.step_delay_min = 60      # limite máximo de velocidade
        self.step_delay_decrease = 10  # ms a menos a cada 5 pontos
        self.points_per_level = 5

        # Cores
        self.text_color = (255, 255, 255)
        self.game_over_color = (255, 80, 80)
