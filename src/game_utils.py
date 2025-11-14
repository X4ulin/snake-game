import random

class Snake:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.snake = [(width // 2, height // 2)]
        self.direction = (1, 0)
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
    
    def generate_food(self):
        while True:
            food = (random.randint(0, self.width - 1), random.randint(0, self.height - 1))
            if food not in self.snake:
                return food
    
    def change_direction(self, new_direction):
        # ✅ CORREÇÃO DEFINITIVA: Não permite mudar para direção oposta
        current_dx, current_dy = self.direction
        new_dx, new_dy = new_direction
        
        # Verifica se é direção oposta
        is_opposite = (current_dx == -new_dx and current_dy == -new_dy)
        
        # Só muda se NÃO for direção oposta
        if not is_opposite:
            self.direction = new_direction
    
    def move(self):
        if self.game_over:
            return
        
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)
        
        # Verificar colisão com as bordas
        if (new_head[0] < 0 or new_head[0] >= self.width or 
            new_head[1] < 0 or new_head[1] >= self.height):
            self.game_over = True
            return
        
        # Verificar colisão com próprio corpo
        if new_head in self.snake:
            self.game_over = True
            return
        
        # Verificar se comeu a comida
        ate_food = (new_head == self.food)
        
        if ate_food:
            self.score += 10
            self.food = self.generate_food()
            self.snake.insert(0, new_head)
        else:
            self.snake.insert(0, new_head)
            self.snake.pop()
    
    def get_game_state(self):
        return {
            'snake': self.snake.copy(),
            'food': self.food,
            'score': self.score,
            'game_over': self.game_over,
            'width': self.width,
            'height': self.height
        }