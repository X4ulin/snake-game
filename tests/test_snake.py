import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.game_utils import Snake

def test_snake_initialization():
    """Testa se a cobra é inicializada corretamente"""
    snake = Snake()
    assert len(snake.snake) == 1
    assert snake.score == 0
    assert not snake.game_over
    print("✅ Teste de inicialização passou!")

def test_snake_movement():
    """Testa se a cobra se move corretamente"""
    snake = Snake()
    initial_head = snake.snake[0]
    snake.move()
    new_head = snake.snake[0]
    # A cabeça deve mudar após o movimento
    assert new_head != initial_head
    print("✅ Teste de movimento passou!")

def test_food_generation():
    """Testa se a comida é gerada em posição válida"""
    snake = Snake()
    food = snake.generate_food()
    assert food not in snake.snake
    assert 0 <= food[0] < snake.width
    assert 0 <= food[1] < snake.height
    print("✅ Teste de geração de comida passou!")

def test_food_eating():
    """Testa se a cobra come a comida e aumenta a pontuação"""
    snake = Snake()
    initial_score = snake.score
    initial_length = len(snake.snake)
    
    # CORREÇÃO: Colocar comida na PRÓXIMA posição, não na atual
    head_x, head_y = snake.snake[0]
    next_position = ((head_x + snake.direction[0]) % snake.width, 
                    (head_y + snake.direction[1]) % snake.height)
    
    # Colocar comida exatamente onde a cobra vai se mover
    snake.food = next_position
    snake.move()
    
    assert snake.score == initial_score + 10
    assert len(snake.snake) == initial_length + 1
    print("✅ Teste de comer comida passou!")

def test_snake_growth():
    """Testa se a cobra cresce ao comer comida"""
    snake = Snake()
    initial_length = len(snake.snake)
    
    # Colocar comida exatamente onde a cobra vai se mover
    head_x, head_y = snake.snake[0]
    next_position = ((head_x + snake.direction[0]) % snake.width, 
                    (head_y + snake.direction[1]) % snake.height)
    snake.food = next_position
    
    snake.move()
    
    # A cobra deve ter crescido
    assert len(snake.snake) == initial_length + 1
    assert snake.score == 10
    print("✅ Teste de crescimento da cobra passou!")

def test_normal_movement_no_growth():
    """Testa que a cobra não cresce quando não come comida"""
    snake = Snake()
    initial_length = len(snake.snake)
    
    # Garantir que não há comida no caminho
    head_x, head_y = snake.snake[0]
    next_position = ((head_x + snake.direction[0]) % snake.width, 
                    (head_y + snake.direction[1]) % snake.height)
    # Se por acaso a comida estiver no caminho, reposicionar
    if snake.food == next_position:
        snake.food = snake.generate_food()
    
    snake.move()
    
    # A cobra NÃO deve crescer
    assert len(snake.snake) == initial_length
    assert snake.score == 0
    print("✅ Teste de movimento sem crescimento passou!")

if __name__ == "__main__":
    test_snake_initialization()
    test_snake_movement()
    test_food_generation()
    test_food_eating()
    test_snake_growth()
    test_normal_movement_no_growth()
    print("🎉 Todos os testes do jogo passaram!")