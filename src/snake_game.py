import pygame
import sys
import random
import os
from game_utils import Snake

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.cell_size = 20
        self.width = 20
        self.height = 20
        self.screen = pygame.display.set_mode((self.width * self.cell_size, self.height * self.cell_size))
        pygame.display.set_caption("Snake Game 🐍 - High Score 🏆")
        self.clock = pygame.time.Clock()
        self.snake = Snake(self.width, self.height)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # 🎨 Sistema de cores
        self.colors = {
            'snake_head': (0, 255, 0),
            'snake_body': (0, 200, 100),
            'snake_tail': (0, 150, 50),
            'food': (255, 0, 0),
            'background': (0, 0, 0),
            'border': (50, 50, 50),
            'text': (255, 255, 255),
            'high_score': (255, 215, 0)  # 🏆 Cor dourada para high score
        }
        
        # 🏆 NOVO: Sistema de High Score
        self.high_score_file = "high_score.txt"
        self.high_score = self.load_high_score()
    
    def load_high_score(self):
        """🏆 Carrega o high score do arquivo, ou 0 se não existir"""
        try:
            if os.path.exists(self.high_score_file):
                with open(self.high_score_file, 'r') as f:
                    return int(f.read().strip())
        except:
            pass
        return 0
    
    def save_high_score(self):
        """🏆 Salva o high score no arquivo"""
        try:
            with open(self.high_score_file, 'w') as f:
                f.write(str(self.high_score))
        except:
            print("⚠️ Erro ao salvar high score")
    
    def update_high_score(self):
        """🏆 Atualiza o high score se necessário"""
        if self.snake.score > self.high_score:
            self.high_score = self.snake.score
            self.save_high_score()
            return True  # Novo recorde!
        return False
    
    def get_snake_color(self, segment_index):
        """🎨 Retorna cor diferente para cada parte da cobra"""
        total_segments = len(self.snake.snake)
        
        if segment_index == 0:  # Cabeça
            return self.colors['snake_head']
        elif segment_index == total_segments - 1:  # Cauda
            return self.colors['snake_tail']
        else:  # Corpo (gradiente)
            progress = segment_index / total_segments
            r = int(self.colors['snake_head'][0] * (1 - progress) + self.colors['snake_tail'][0] * progress)
            g = int(self.colors['snake_head'][1] * (1 - progress) + self.colors['snake_tail'][1] * progress)
            b = int(self.colors['snake_head'][2] * (1 - progress) + self.colors['snake_tail'][2] * progress)
            return (r, g, b)
    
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
                    # 🏆 NOVO: Atualiza high score antes de reiniciar
                    new_record = self.update_high_score()
                    self.snake = Snake(self.width, self.height)
                    if new_record:
                        print("🎉 NOVO RECORDE!")
                # 🎨 Tecla C para mudar cores
                elif event.key == pygame.K_c:
                    self.change_color_theme()
        return True
    
    def change_color_theme(self):
        """🎨 Muda o tema de cores aleatoriamente"""
        themes = [
            {  # Tema Verde (padrão)
                'snake_head': (0, 255, 0),
                'snake_body': (0, 200, 100),
                'snake_tail': (0, 150, 50),
                'food': (255, 0, 0)
            },
            {  # Tema Azul
                'snake_head': (0, 100, 255),
                'snake_body': (50, 150, 255),
                'snake_tail': (0, 50, 200),
                'food': (255, 200, 0)
            },
            {  # Tema Roxo
                'snake_head': (180, 0, 255),
                'snake_body': (150, 50, 200),
                'snake_tail': (100, 0, 150),
                'food': (0, 255, 200)
            },
            {  # Tema Fogo
                'snake_head': (255, 100, 0),
                'snake_body': (255, 150, 50),
                'snake_tail': (200, 50, 0),
                'food': (0, 200, 255)
            }
        ]
        
        new_theme = random.choice(themes)
        self.colors.update(new_theme)
        print("🎨 Tema de cores alterado!")
    
    def draw(self):
        # Fundo
        self.screen.fill(self.colors['background'])
        
        # Desenhar bordas
        pygame.draw.rect(self.screen, self.colors['border'], 
                        (0, 0, self.width * self.cell_size, self.height * self.cell_size), 2)
        
        # 🎨 Desenhar cobra com cores diferentes
        for i, segment in enumerate(self.snake.snake):
            segment_color = self.get_snake_color(i)
            pygame.draw.rect(self.screen, segment_color, 
                           (segment[0] * self.cell_size, segment[1] * self.cell_size, 
                            self.cell_size, self.cell_size))
            
            # Detalhes na cabeça (olhos)
            if i == 0:
                eye_size = self.cell_size // 5
                dx, dy = self.snake.direction
                if dx != 0:  # Indo horizontalmente
                    pygame.draw.circle(self.screen, (0, 0, 0), 
                                    (segment[0] * self.cell_size + self.cell_size//2 + dx*eye_size*2, 
                                     segment[1] * self.cell_size + self.cell_size//3), 
                                    eye_size)
                    pygame.draw.circle(self.screen, (0, 0, 0), 
                                    (segment[0] * self.cell_size + self.cell_size//2 + dx*eye_size*2, 
                                     segment[1] * self.cell_size + 2*self.cell_size//3), 
                                    eye_size)
                else:  # Indo verticalmente
                    pygame.draw.circle(self.screen, (0, 0, 0), 
                                    (segment[0] * self.cell_size + self.cell_size//3, 
                                     segment[1] * self.cell_size + self.cell_size//2 + dy*eye_size*2), 
                                    eye_size)
                    pygame.draw.circle(self.screen, (0, 0, 0), 
                                    (segment[0] * self.cell_size + 2*self.cell_size//3, 
                                     segment[1] * self.cell_size + self.cell_size//2 + dy*eye_size*2), 
                                    eye_size)
        
        # Desenhar comida
        pygame.draw.rect(self.screen, self.colors['food'], 
                        (self.snake.food[0] * self.cell_size, self.snake.food[1] * self.cell_size, 
                         self.cell_size, self.cell_size))
        
        # 🏆 NOVO: Desenhar pontuação e high score
        score_x = 10
        score_y = 10
        
        # Score atual
        score_text = self.font.render(f"Score: {self.snake.score}", True, self.colors['text'])
        self.screen.blit(score_text, (score_x, score_y))
        
        # High Score (em dourado)
        high_score_text = self.font.render(f"High Score: {self.high_score}", True, self.colors['high_score'])
        high_score_rect = high_score_text.get_rect(topright=(self.width * self.cell_size - 10, score_y))
        self.screen.blit(high_score_text, high_score_rect)
        
        # 🏆 NOVO: Indicador de novo recorde
        if self.snake.score > 0 and self.snake.score == self.high_score:
            record_text = self.small_font.render("NOVO RECORDE! 🏆", True, (255, 215, 0))
            record_rect = record_text.get_rect(center=(self.width * self.cell_size // 2, 25))
            self.screen.blit(record_text, record_rect)
        
        # 🎨 Instrução de cores
        color_text = self.small_font.render("Pressione C para mudar cores", True, (150, 150, 150))
        self.screen.blit(color_text, (10, self.height * self.cell_size - 20))
        
        # Game Over
        if self.snake.game_over:
            # 🏆 NOVO: Atualiza high score no game over
            new_record = self.update_high_score()
            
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
            
            # 🏆 NOVO: Mensagem especial se bateu recorde
            if new_record:
                record_message = self.font.render("🎉 NOVO RECORDE! 🎉", True, (255, 215, 0))
                record_rect = record_message.get_rect(center=(self.width * self.cell_size // 2, self.height * self.cell_size // 2 - 80))
                self.screen.blit(record_message, record_rect)
            
            game_over_text = self.font.render("GAME OVER", True, (255, 0, 0))
            collision_text = self.small_font.render(f"Colisão: {collision_type}", True, (255, 255, 0))
            restart_text = self.small_font.render("Pressione R para reiniciar", True, self.colors['text'])
            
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
            self.clock.tick(10)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = SnakeGame()
    game.run()