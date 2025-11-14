import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.game_utils import Snake

def test_direction_change():
    """Testa mudança de direção"""
    snake = Snake()
    snake.change_direction((0, 1))  # Para baixo
    assert snake.direction == (0, 1)
    print("✅ Teste de mudança de direção passou!")

def test_opposite_direction_block():
    """Testa que não pode ir na direção oposta"""
    snake = Snake()
    snake.direction = (1, 0)  # Direita
    snake.change_direction((-1, 0))  # Tentar ir para esquerda
    # Não deve mudar para direção oposta
    assert snake.direction == (1, 0)
    print("✅ Teste de bloqueio de direção oposta passou!")

def test_game_state():
    """Testa se o estado do jogo é retornado corretamente"""
    snake = Snake()
    state = snake.get_game_state()
    
    assert 'snake' in state
    assert 'food' in state
    assert 'score' in state
    assert 'game_over' in state
    assert 'width' in state
    assert 'height' in state
    print("✅ Teste de estado do jogo passou!")