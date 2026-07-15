import pygame
import random
import sys

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Survivor")

clock = pygame.time.Clock()

BLACK = (10, 10, 25)
WHITE = (255, 255, 255)
BLUE = (50, 130, 255)
RED = (220, 60, 60)
YELLOW = (255, 220, 70)
GREEN = (70, 220, 120)

font = pygame.font.SysFont("Arial", 28)
small_font = pygame.font.SysFont("Arial", 21)
section_font = pygame.font.SysFont("Arial", 25, bold=True)
big_font = pygame.font.SysFont("Arial", 55)

player_speed = 7


def draw_text(text, x, y, font_type=font, color=WHITE):
    image = font_type.render(text, True, color)
    screen.blit(image, (x, y))


def reset_game():
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 70, 50, 50)
    meteors = []
    score = 0
    lives = 3
    level = 1
    meteor_speed = 4
    meteor_timer = 0

    return (
        player,
        meteors,
        score,
        lives,
        level,
        meteor_speed,
        meteor_timer,
    )


def create_meteor(meteors):
    size = random.randint(35, 55)
    x = random.randint(0, WIDTH - size)

    meteor = pygame.Rect(x, -size, size, size)
    meteors.append(meteor)


def draw_player(player):
    pygame.draw.rect(screen, BLUE, player)

    pygame.draw.polygon(
        screen,
        GREEN,
        [
            (player.centerx, player.y - 18),
            (player.x, player.bottom),
            (player.right, player.bottom),
        ],
    )


def main_menu():
    screen.fill(BLACK)

    draw_text("SPACE SURVIVOR", 190, 120, big_font, YELLOW)
    draw_text("1 - Oyuna Başla", 290, 250)
    draw_text("2 - Kılavuz", 315, 300)
    draw_text("ESC - Çıkış", 325, 350)

    pygame.display.update()


def guide_screen():
    screen.fill(BLACK)

    draw_text("KILAVUZ", 290, 25, big_font, YELLOW)

    draw_text("OYUNUN AMACI", 55, 100, section_font, GREEN)
    draw_text(
        "• Meteorlardan kaçarak mümkün olduğunca uzun süre hayatta kal.",
        70,
        135,
        small_font,
    )
    draw_text(
        "• Daha yüksek puan kazanarak seviyeni artır.",
        70,
        165,
        small_font,
    )

    draw_text("KONTROLLER", 55, 210, section_font, GREEN)
    draw_text("• Sol ok tuşu: Sola hareket et.", 70, 245, small_font)
    draw_text("• Sağ ok tuşu: Sağa hareket et.", 70, 275, small_font)

    draw_text("SEVİYE SİSTEMİ", 55, 320, section_font, GREEN)
    draw_text("• Her 500 puanda bir seviye artar.", 70, 355, small_font)
    draw_text(
        "• Seviye arttıkça meteorların düşme hızı yükselir.",
        70,
        385,
        small_font,
    )
    draw_text(
        "• Böylece oyun giderek zorlaşır.",
        70,
        415,
        small_font,
    )

    draw_text("CAN SİSTEMİ", 55, 460, section_font, GREEN)
    draw_text("• Oyuncu oyuna 3 can ile başlar.", 70, 495, small_font)
    draw_text(
        "• Meteor ile çarpışıldığında 1 can kaybedilir.",
        70,
        525,
        small_font,
    )
    draw_text(
        "• Can sayısı sıfıra ulaştığında oyun sona erer.",
        70,
        555,
        small_font,
    )

    draw_text("B - Ana menüye dön", 565, 555, small_font, YELLOW)

    pygame.display.update()


def game_over_screen(score):
    screen.fill(BLACK)

    draw_text("OYUN BİTTİ", 250, 150, big_font, RED)
    draw_text(f"Skor: {score}", 340, 250)
    draw_text("R - Yeniden Başlat", 280, 330)
    draw_text("M - Ana Menü", 310, 370)
    draw_text("ESC - Çıkış", 325, 410)

    pygame.display.update()


state = "menu"

(
    player,
    meteors,
    score,
    lives,
    level,
    meteor_speed,
    meteor_timer,
) = reset_game()

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if state == "menu":
                if event.key == pygame.K_1:
                    (
                        player,
                        meteors,
                        score,
                        lives,
                        level,
                        meteor_speed,
                        meteor_timer,
                    ) = reset_game()

                    state = "game"

                elif event.key == pygame.K_2:
                    state = "guide"

            elif state == "guide":
                if event.key == pygame.K_b:
                    state = "menu"

            elif state == "game_over":
                if event.key == pygame.K_r:
                    (
                        player,
                        meteors,
                        score,
                        lives,
                        level,
                        meteor_speed,
                        meteor_timer,
                    ) = reset_game()

                    state = "game"

                elif event.key == pygame.K_m:
                    state = "menu"

    if state == "menu":
        main_menu()

    elif state == "guide":
        guide_screen()

    elif state == "game":
        screen.fill(BLACK)

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and player.x > 0:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] and player.x < WIDTH - player.width:
            player.x += player_speed

        meteor_timer += 1

        if meteor_timer > max(12, 40 - level * 2):
            create_meteor(meteors)
            meteor_timer = 0

        score += 1

        if score % 500 == 0:
            level += 1
            meteor_speed += 1

        for meteor in meteors[:]:
            meteor.y += meteor_speed

            if meteor.y > HEIGHT:
                meteors.remove(meteor)

            elif meteor.colliderect(player):
                meteors.remove(meteor)
                lives -= 1

        draw_player(player)

        for meteor in meteors:
            pygame.draw.ellipse(screen, RED, meteor)

        draw_text(f"Skor: {score}", 20, 20)
        draw_text(f"Can: {lives}", 20, 55)
        draw_text(f"Seviye: {level}", 20, 90)

        if lives <= 0:
            state = "game_over"

        pygame.display.update()

    elif state == "game_over":
        game_over_screen(score)

pygame.quit()
sys.exit()