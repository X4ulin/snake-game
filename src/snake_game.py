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
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.snake = Snake(self.width, self.height)
        self.font = pygame.font.Font(None, 36)
    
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
        
        # Desenhar cobra
        for segment in self.snake.snake:
            pygame.draw.rect(self.screen, (0, 255, 0), 
                           (segment[0] * self.cell_size, segment[1] * self.cell_size, 
                            self.cell_size, self.cell_size))
        
        # Desenhar comida
        pygame.draw.rect(self.screen, (255, 0, 0), 
                        (self.snake.food[0] * self.cell_size, self.snake.food[1] * self.cell_size, 
                         self.cell_size, self.cell_size))
        
        # Desenhar pontuação
        score_text = self.font.render(f"Score: {self.snake.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))
        
        # Game Over
        if self.snake.game_over:
            game_over_text = self.font.render("GAME OVER - Press R to restart", True, (255, 255, 255))
            text_rect = game_over_text.get_rect(center=(self.width * self.cell_size // 2, self.height * self.cell_size // 2))
            self.screen.blit(game_over_text, text_rect)
        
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