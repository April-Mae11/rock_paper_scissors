import pygame
import random
import sys


pygame.init()

WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock, Paper, Scissors – Twist Edition")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
GREEN = (0, 180, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
YELLOW = (230, 180, 0)

font = pygame.font.Font(None, 40)
small_font = pygame.font.Font(None, 28)

choices = ["Rock", "Paper", "Scissors"]

buttons = {
    "Rock": pygame.Rect(100, 300, 120, 50),
    "Paper": pygame.Rect(260, 300, 120, 50),
    "Scissors": pygame.Rect(420, 300, 120, 50),
}
restart_button = pygame.Rect(WIDTH//2 - 60, 380, 120, 40)

player_choice = None
computer_choice = None
result = ""
player_score = 0
computer_score = 0
game_over = False
last_player_choice = None

def get_result(player, computer):
    if player == computer:
        return "It's a Tie!"
    elif (
        (player == "Rock" and computer == "Scissors")
        or (player == "Paper" and computer == "Rock")
        or (player == "Scissors" and computer == "Paper")
    ):
        return "You Win!"
    else:
        return "You Lose!"

def computer_play(last_player):
    # Randomly decide mood
    mood = random.choice(["Smart", "Reckless"])
    if mood == "Reckless" or not last_player:
        return random.choice(choices)
    # Smart mood: tries to counter your last move
    if last_player == "Rock":
        return "Paper"
    elif last_player == "Paper":
        return "Scissors"
    else:
        return "Rock"

def draw_text(text, font, color, x, y):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

# Main loop
running = True
while running:
    screen.fill(WHITE)
    
    draw_text("Rock, Paper, Scissors – Twist Mode", font, BLACK, 70, 40)
    draw_text(f"Player: {player_score}   Computer: {computer_score}", small_font, BLUE, 190, 100)
    
    # Draw buttons
    if not game_over:
        for text, rect in buttons.items():
            pygame.draw.rect(screen, GRAY, rect, border_radius=10)
            label = font.render(text, True, BLACK)
            screen.blit(label, (rect.x + 10, rect.y + 10))
    else:
        pygame.draw.rect(screen, YELLOW, restart_button, border_radius=10)
        draw_text("Restart", small_font, BLACK, restart_button.x + 20, restart_button.y + 8)

    # Display choices and result
    if player_choice:
        draw_text(f"You chose: {player_choice}", small_font, BLUE, 180, 160)
        draw_text(f"Computer chose: {computer_choice}", small_font, RED, 180, 190)
        color = GREEN if "Win" in result else RED if "Lose" in result else BLACK
        draw_text(result, font, color, WIDTH//2 - 70, 230)

    # Check if game is over
    if player_score == 5 or computer_score == 5:
        game_over = True
        winner = "You Win the Match!" if player_score > computer_score else "Computer Wins the Match!"
        draw_text(winner, font, GREEN if "You" in winner else RED, WIDTH//2 - 170, 330)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if not game_over:
                for choice, rect in buttons.items():
                    if rect.collidepoint(event.pos):
                        player_choice = choice
                        computer_choice = computer_play(last_player_choice)
                        last_player_choice = player_choice
                        result = get_result(player_choice, computer_choice)
                        
                        if "Win" in result:
                            player_score += 1
                        elif "Lose" in result:
                            computer_score += 1
            else:
                if restart_button.collidepoint(event.pos):
                    player_choice = None
                    computer_choice = None
                    result = ""
                    player_score = 0
                    computer_score = 0
                    game_over = False

    pygame.display.flip()

pygame.quit()
