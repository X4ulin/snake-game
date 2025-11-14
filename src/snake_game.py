import pygame
import sys
from game_utils import Snake

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.cell_size = 20
        self.width = 20
        self.height = 20
        self.screen = pygame.display.set_mode((self.width * self.cell_size, self.height * self.cell_size))
        pygame.display.set_caption("Snake Game - Colisão com Bordas")
        self.clock = pygame.time.Clock()
        self.snake = Snake(self.width, self.height)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.snake.change_direction((0, -1))
                elif event.key == pygame.K_DOWN:
                    self.snake.change_direction((0, 1))
                elif event.key == pygame.K_LEFT:
                    self.snake.change_direction((-1, 0))
                elif event.key == pygame.K_RIGHT:
                    self.snake.change_direction((1, 0))
                elif event.key == pygame.K_r and self.snake.game_over:
                    self.snake = Snake(self.width, self.height)
        return True
    
    def draw(self):
        self.screen.fill((0, 0, 0))
        
        # Desenhar bordas (opcional - visual)
        pygame.draw.rect(self.screen, (50, 50, 50), 
                        (0, 0, self.width * self.cell_size, self.height * self.cell_size), 2)
        
        # Desenhar cobra
        for i, segment in enumerate(self.snake.snake):
            color = (0, 255, 0) if i == 0 else (0, 200, 0)  # Cabeça mais clara
            pygame.draw.rect(self.screen, color, 
                           (segment[0] * self.cell_size, segment[1] * self.cell_size, 
                            self.cell_size, self.cell_size))
        
        # Desenhar comida
        pygame.draw.rect(self.screen, (255, 0, 0), 
                        (self.snake.food[0] * self.cell_size, self.snake.food[1] * self.cell_size, 
                         self.cell_size, self.cell_size))
        
        # Desenhar pontuação
        score_text = self.font.render(f"Score: {self.snake.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))
        
        # Game Over - Mensagem específica para colisão com bordas
        if self.snake.game_over:
            head_x, head_y = self.snake.snake[0]
            
            # Detectar tipo de colisão
            collision_type = "PAREDE"
            if head_x < 0:
                collision_type = "PAREDE ESQUERDA"
            elif head_x >= self.snake.width:
                collision_type = "PAREDE DIREITA" 
            elif head_y < 0:
                collision_type = "PAREDE SUPERIOR"
            elif head_y >= self.snake.height:
                collision_type = "PAREDE INFERIOR"
            elif len(self.snake.snake) > 1 and self.snake.snake[0] in self.snake.snake[1:]:
                collision_type = "PRÓPRIO CORPO"
            
            game_over_text = self.font.render("GAME OVER", True, (255, 0, 0))
            collision_text = self.small_font.render(f"Colisão: {collision_type}", True, (255, 255, 0))
            restart_text = self.small_font.render("Pressione R para reiniciar", True, (255, 255, 255))
            
            text_rect = game_over_text.get_rect(center=(self.width * self.cell_size // 2, self.height * self.cell_size // 2 - 30))
            collision_rect = collision_text.get_rect(center=(self.width * self.cell_size // 2, self.height * self.cell_size // 2))
            restart_rect = restart_text.get_rect(center=(self.width * self.cell_size // 2, self.height * self.cell_size // 2 + 30))
            
            self.screen.blit(game_over_text, text_rect)
            self.screen.blit(collision_text, collision_rect)
            self.screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.snake.move()
            self.draw()
            self.clock.tick(10)  # Controla a velocidade do jogo
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = SnakeGame()
    game.run()