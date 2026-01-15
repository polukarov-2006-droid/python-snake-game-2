import pygame
import random
import sys


class GameObject:
    """Базовый класс для всех игровых объектов."""

    def __init__(self, position=None):
        """
        Инициализирует игровой объект.

        Args:
            position (tuple): Начальная позиция объекта (x, y)
        """
        self.position = position or (0, 0)
        self.body_color = None

    def draw(self, surface):
        """
        Абстрактный метод для отрисовки объекта.

        Args:
            surface (pygame.Surface): Поверхность для отрисовки
        """
        pass


class Apple(GameObject):
    """Класс яблока."""

    def __init__(self, position=None):
        """
        Инициализирует яблоко.

        Args:
            position (tuple): Начальная позиция яблока
        """
        super().__init__(position)
        self.body_color = (255, 0, 0)
        if position is None:
            self.randomize_position()

    def randomize_position(self, snake_positions=None):
        """
        Устанавливает случайное положение яблока.

        Args:
            snake_positions (list): Список позиций змейки
        """
        while True:
            x = random.randint(0, 31) * 20
            y = random.randint(0, 23) * 20
            self.position = (x, y)

            if snake_positions is None or self.position not in snake_positions:
                break

    def draw(self, surface):
        """
        Отрисовывает яблоко на поверхности.

        Args:
            surface (pygame.Surface): Поверхность для отрисовки
        """
        pygame.draw.rect(
            surface,
            self.body_color,
            (self.position[0], self.position[1], 20, 20)
        )


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self, position=None):
        """
        Инициализирует змейку.

        Args:
            position (tuple): Начальная позиция головы змейки
        """
        super().__init__(position)
        self.body_color = (0, 255, 0)
        self.length = 1
        self.positions = [position or (320, 240)]
        self.direction = pygame.K_RIGHT
        self.next_direction = None

    def update_direction(self):
        """Обновляет направление движения змейки."""
        if self.next_direction is not None:
            if (self.next_direction == pygame.K_UP
                    and self.direction != pygame.K_DOWN):
                self.direction = self.next_direction
            elif (self.next_direction == pygame.K_DOWN
                  and self.direction != pygame.K_UP):
                self.direction = self.next_direction
            elif (self.next_direction == pygame.K_LEFT
                  and self.direction != pygame.K_RIGHT):
                self.direction = self.next_direction
            elif (self.next_direction == pygame.K_RIGHT
                  and self.direction != pygame.K_LEFT):
                self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Перемещает змейку на одну ячейку."""
        head_x, head_y = self.positions[0]

        if self.direction == pygame.K_UP:
            head_y -= 20
        elif self.direction == pygame.K_DOWN:
            head_y += 20
        elif self.direction == pygame.K_LEFT:
            head_x -= 20
        elif self.direction == pygame.K_RIGHT:
            head_x += 20

        if head_x < 0:
            head_x = 620
        elif head_x >= 640:
            head_x = 0
        if head_y < 0:
            head_y = 460
        elif head_y >= 480:
            head_y = 0

        self.positions.insert(0, (head_x, head_y))

        if len(self.positions) > self.length:
            self.positions.pop()

    def draw(self, surface):
        """
        Отрисовывает змейку на поверхности.

        Args:
            surface (pygame.Surface): Поверхность для отрисовки
        """
        for position in self.positions:
            pygame.draw.rect(
                surface,
                self.body_color,
                (position[0], position[1], 20, 20)
            )

    def get_head_position(self):
        """
        Возвращает позицию головы змейки.

        Returns:
            tuple: Координаты головы (x, y)
        """
        return self.positions[0]

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions = [(320, 240)]
        self.direction = pygame.K_RIGHT
        self.next_direction = None

    def grow(self):
        """Увеличивает длину змейки на один сегмент."""
        self.length += 1


def handle_keys(snake):
    """
    Обрабатывает нажатия клавиш.

    Args:
        snake (Snake): Объект змейки
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_DOWN,
                             pygame.K_LEFT, pygame.K_RIGHT):
                snake.next_direction = event.key


def main():
    """Основная функция игры."""
    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    pygame.display.set_caption('Изгиб Питона')
    clock = pygame.time.Clock()

    snake = Snake()
    apple = Apple()

    while True:
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        if snake.get_head_position() == apple.position:
            snake.grow()
            apple.randomize_position(snake.positions)

        head_pos = snake.get_head_position()
        if head_pos in snake.positions[1:]:
            snake.positions = [head_pos]
            snake.length = 1

        screen.fill((0, 0, 0))
        apple.draw(screen)
        snake.draw(screen)
        pygame.display.update()
        clock.tick(20)


if __name__ == '__main__':
    main()
