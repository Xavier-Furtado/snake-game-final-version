class Settings:
    """Uma classe para armazenar as configurações do jogo Snake."""

    def __init__(self):
        """Inicializar as configurações do jogo."""
        self.screen_width = 800
        self.screen_height = 640

        # Grelha de 18x12 células de 40 px (igual aos quadrados do fundo-cobra.png)
        self.cell_size = 40
        self.cols = 18
        self.rows = 12

        # Posição do tabuleiro no ecrã (centrado na horizontal, espaço em cima para a pontuação)
        self.board_width = self.cols * self.cell_size    # 720
        self.board_height = self.rows * self.cell_size   # 480
        self.board_x = (self.screen_width - self.board_width) // 2
        self.board_y = 100

        # Zona da imagem fundo-cobra.png que contém os 18x12 quadrados
        # (x, y, largura, altura) em píxeis da imagem original
        self.board_img_crop = (40, 100, 720, 480)

        # Imagens
        self.screen_background_img = "images/fundo-cobra.png"
        self.snake_head_img = "images/snake_head.png"
        self.snake_body_img = "images/snake_body.png"
        self.food_img = "images/food.png"

        # Velocidade e pontuação
        self.fps = 8
        self.text_color = (255, 255, 255)
