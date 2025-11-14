import sys
import os

# Adicionar o diretório pai ao path para importar os módulos
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.game_utils import Snake

print("=== 🐍 DIAGNÓSTICO DO SNAKE GAME ===")
print()

# Teste 1: Situação inicial
print("1. SITUAÇÃO INICIAL:")
snake = Snake()
print(f"   Posição da cobra: {snake.snake[0]}")
print(f"   Direção: {snake.direction}")
print(f"   Comida: {snake.food}")
print(f"   Score: {snake.score}")
print(f"   Comprimento: {len(snake.snake)}")
print()

# Teste 2: Verificar próximo movimento
print("2. PRÓXIMO MOVIMENTO:")
head_x, head_y = snake.snake[0]
next_position = ((head_x + snake.direction[0]) % snake.width, 
                (head_y + snake.direction[1]) % snake.height)
print(f"   Próxima posição: {next_position}")
print(f"   Comida está no caminho? {snake.food == next_position}")
print()

# Teste 3: Executar movimento
print("3. EXECUTANDO MOVIMENTO:")
snake.move()
print(f"   Após mover - Score: {snake.score}")
print(f"   Após mover - Cobra: {snake.snake}")
print(f"   Após mover - Comida: {snake.food}")
print(f"   Após mover - Comprimento: {len(snake.snake)}")
print()

# Teste 4: Teste controlado - forçar comer comida
print("4. TESTE CONTROLADO - FORÇAR COMER COMIDA:")
snake2 = Snake()
print(f"   Cobra 2 posição: {snake2.snake[0]}")
print(f"   Cobra 2 direção: {snake2.direction}")

# Colocar comida exatamente na frente
head_x, head_y = snake2.snake[0]
next_pos = ((head_x + snake2.direction[0]) % snake2.width, 
           (head_y + snake2.direction[1]) % snake2.height)
snake2.food = next_pos
print(f"   Comida colocada em: {snake2.food}")

print("   Antes de mover:")
print(f"   - Score: {snake2.score}")
print(f"   - Comprimento: {len(snake2.snake)}")

snake2.move()
print("   Após mover:")
print(f"   - Score: {snake2.score}")
print(f"   - Comprimento: {len(snake2.snake)}")
print(f"   - Comeu comida? {snake2.score > 0}")
print()

print("=== ✅ FIM DO DIAGNÓSTICO ===")