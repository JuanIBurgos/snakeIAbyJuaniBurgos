import pygame
import sys
import time
from snake import Snake
from food import Food

pygame.init()
pygame.mixer.init()

# Configuración pantalla
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game 🐍")

# Colores
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

clock = pygame.time.Clock()

# Sonidos
EAT_SOUND = pygame.mixer.Sound("soundJuego/mp3/01_Acierto.mp3")
LOSE_SOUND = pygame.mixer.Sound("soundJuego/mp3/05_perdiVida.mp3")
EAT_SOUND.set_volume(0.8)
LOSE_SOUND.set_volume(0.8)

# Ya no necesitamos paredes, solo velocidades diferentes

def select_difficulty():
    """Pantalla para seleccionar dificultad"""
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 1  # Nivel 1
                elif event.key == pygame.K_2:
                    return 2  # Nivel 2
                elif event.key == pygame.K_3:
                    return 3  # Nivel 3
        
        screen.fill(BLACK)
        
        # Título
        title_text = font.render("SELECCIONA DIFICULTAD", True, GREEN)
        title_rect = title_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 80))
        screen.blit(title_text, title_rect)
        
        # Opciones
        level1_text = font.render("1 - PRINCIPIANTE (Velocidad lenta)", True, WHITE)
        level1_rect = level1_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 30))
        screen.blit(level1_text, level1_rect)
        
        level2_text = font.render("2 - MEDIO (Velocidad normal)", True, WHITE)
        level2_rect = level2_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 10))
        screen.blit(level2_text, level2_rect)
        
        level3_text = font.render("3 - DIFÍCIL (Velocidad alta)", True, WHITE)
        level3_rect = level3_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 50))
        screen.blit(level3_text, level3_rect)
        
        # Instrucciones
        instruc_text = small_font.render("Presiona 1, 2 o 3 para seleccionar", True, GREEN)
        instruc_rect = instruc_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 100))
        screen.blit(instruc_text, instruc_rect)
        
        pygame.display.update()
        clock.tick(10)

def game_loop(level):
    snake = Snake()
    food = Food(WIDTH, HEIGHT, CELL_SIZE)
    score = 0
    
    # Configurar velocidad según nivel
    if level == 1:  # Principiante
        speed = 8
    elif level == 2:  # Medio
        speed = 12
    else:  # level == 3 - Difícil
        speed = 18

    # Música de fondo solo durante la partida
    pygame.mixer.music.load("soundJuego/mp3/02_Fondos.mp3")
    pygame.mixer.music.set_volume(0.6)
    pygame.mixer.music.play(-1)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            snake.change_direction("UP")
        if keys[pygame.K_DOWN]:
            snake.change_direction("DOWN")
        if keys[pygame.K_LEFT]:
            snake.change_direction("LEFT")
        if keys[pygame.K_RIGHT]:
            snake.change_direction("RIGHT")

        snake.move()

        # Colisión con comida
        if snake.body[0] == food.position:
            EAT_SOUND.play()
            snake.grow()
            food.new_position(WIDTH, HEIGHT, CELL_SIZE, snake.body)
            score += 1

        # Colisión con límites
        x, y = snake.body[0]
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            LOSE_SOUND.play()
            pygame.mixer.music.stop()
            break

        # Colisión con sí mismo
        if snake.body[0] in snake.body[1:]:
            LOSE_SOUND.play()
            pygame.mixer.music.stop()
            break

        screen.fill(BLACK)
            
        snake.draw(screen, GREEN, CELL_SIZE)
        food.draw(screen, RED, CELL_SIZE)

        # Mostrar nivel actual
        font = pygame.font.Font(None, 24)
        level_text = font.render(f"Nivel: {level}", True, WHITE)
        screen.blit(level_text, (10, 10))
        
        # Mostrar puntuación
        score_text = font.render(f"Puntuación: {score}", True, WHITE)
        screen.blit(score_text, (10, 40))

        pygame.display.update()
        clock.tick(speed)

    return score, level

def show_game_over_screen(score, level):
    """Muestra la pantalla de Game Over con opción de reiniciar"""
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True  # Reiniciar juego
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_m:
                    return "menu"  # Volver al menú
        
        screen.fill(BLACK)
        
        # Texto Game Over
        game_over_text = font.render("GAME OVER!", True, RED)
        game_over_rect = game_over_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 50))
        screen.blit(game_over_text, game_over_rect)
        
        # Puntuación y nivel
        score_text = font.render(f"Puntuación: {score} - Nivel: {level}", True, GREEN)
        score_rect = score_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 10))
        screen.blit(score_text, score_rect)
        
        # Instrucciones
        restart_text = small_font.render("Presiona R para reiniciar, M para menú o Q para salir", True, GREEN)
        restart_rect = restart_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 30))
        screen.blit(restart_text, restart_rect)
        
        pygame.display.update()
        clock.tick(10)

if __name__ == "__main__":
    while True:
        level = select_difficulty()
        while True:
            score, current_level = game_loop(level)
            result = show_game_over_screen(score, current_level)
            if result == "menu":
                break  # Volver al menú principal
            elif not result:
                pygame.quit()
                sys.exit()