import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.game_utils import Snake  # ✅ ESTA LINHA É ESSENCIAL!
def test_wall_collision_left():
    """Testa colisão com parede esquerda"""
    snake = Snake(5, 5)
    
    # Posicionar cobra na borda esquerda
    snake.snake[0] = (0, 2)  # Borda esquerda
    snake.change_direction((-1, 0))  # Mover para esquerda
    
    snake.move()
    
    # DEBUG: Vamos ver o que aconteceu
    print(f"Posição após mover: {snake.snake[0]}")
    print(f"Game Over: {snake.game_over}")
    
    assert snake.game_over, f"Game Over deveria ser True, mas é {snake.game_over}. Posição: {snake.snake[0]}"
    print("✅ Teste de colisão com parede esquerda passou!")