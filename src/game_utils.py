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
        # Não permitir movimento contrário
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction
    
    def move(self):
        if self.game_over:
            return
        
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = ((head_x + dx) % self.width, (head_y + dy) % self.height)
        
        # Verificar colisão com próprio corpo
        if new_head in self.snake:
            self.game_over = True
            return
        
        # Verificar se comeu a comida ANTES de mover
        ate_food = False
        if new_head == self.food:
            self.score += 10
            ate_food = True
            self.food = self.generate_food()
        
        # Mover a cobra
        self.snake.insert(0, new_head)
        
        # Só remover a cauda se não comeu comida
        if not ate_food:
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