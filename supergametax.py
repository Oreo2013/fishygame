from pygame import *

init()


mixer.init()

MENU_MUSIC = "menuha.mp3"
GAME_MUSIC = "pipecore.mp3"
WIN_MUSIC  = "uwin.mp3"

current_music = None

def play_music(track):
    global current_music
    if current_music != track:
        mixer.music.stop()
        mixer.music.load(track)
        mixer.music.set_volume(0.5)
        mixer.music.play(-1)
        current_music = track

window = display.set_mode((1000, 700))
display.set_caption("supergameta")
clock = time.Clock()

font_main = font.SysFont(None, 60)
font_win = font.SysFont(None, 100)

bg_menu = image.load("akvanta_fona.png")
bg_menu = transform.scale(bg_menu, (1000, 700))

try:
    bg_game = image.load("background_vodafon.png") 
    bg_game = transform.scale(bg_game, (1000, 700))
except:
    bg_game = Surface((1000, 700))
    bg_game.fill((20, 20, 80))

class Player:
    def __init__(self, x, y, width, height, speed, img_path):
        self.rect = Rect(x, y, width, height)
        self.speed = speed
        try:
            self.image = image.load(img_path)
            self.image = transform.scale(self.image, (width, height))
        except:
            self.image = Surface((width, height))
            self.image.fill((0, 100, 255))

    def update(self, walls):
        keys = key.get_pressed()
        old_pos = self.rect.copy()

        if keys[K_w]: self.rect.y -= self.speed
        if keys[K_s]: self.rect.y += self.speed
        if keys[K_a]: self.rect.x -= self.speed
        if keys[K_d]: self.rect.x += self.speed

        for wall in walls:
            if self.rect.colliderect(wall):
                self.rect = old_pos

    def draw(self, surface):
        surface.blit(self.image, self.rect.topleft)

class Enemy:
    def __init__(self, x, y, width, height, speed, img_path, x_max):
        self.rect = Rect(x, y, width, height)
        self.speed = speed
        self.x_min = x
        self.x_max = x_max
        self.direction = "right"
        try:
            self.image = image.load(img_path)
            self.image = transform.scale(self.image, (width, height))
        except:
            self.image = Surface((width, height))
            self.image.fill((255, 0, 0))

    def update(self):
        if self.direction == "right":
            self.rect.x += self.speed
            if self.rect.x >= self.x_max:
                self.direction = "left"
        else:
            self.rect.x -= self.speed
            if self.rect.x <= self.x_min:
                self.direction = "right"

    def draw(self, surface):
        surface.blit(self.image, self.rect.topleft)

player = Player(800, 550, 50, 50, 5, "fish.png")
enemy = Enemy(300, 300, 50, 50, 3, "enamek.png", 830)

finish_rect = Rect(450, 50, 100, 50)
button_rect = Rect(0, 0, 300, 100)
button_rect.center = (500, 350)

level_1 = [
    Rect(100, 100, 350, 15), Rect(550, 100, 350, 15),
    Rect(100, 100, 15, 515), Rect(100, 600, 800, 15),
    Rect(885, 100, 15, 515), Rect(250, 480, 15, 120),
    Rect(100, 480, 650, 15), Rect(250, 350, 500, 15),
    Rect(250, 200, 15, 150), Rect(580, 100, 15, 250),
    Rect(400, 250, 180, 15), Rect(550, 480, 15, 70)
]

level_2 = [
    Rect(100, 100, 320, 15), Rect(580, 100, 320, 15),
    Rect(100, 100, 15, 515), Rect(100, 600, 800, 15),
    Rect(885, 100, 15, 515), Rect(700, 450, 185, 15),
    Rect(300, 450, 400, 15), Rect(300, 300, 15, 150),
    Rect(450, 200, 15, 150), Rect(450, 350, 250, 15),
    Rect(580, 200, 150, 15), Rect(250, 200, 200, 15),
    Rect(400, 100, 15, 100), Rect(580, 100, 15, 100)
]

level_3 = [
    Rect(100, 100, 350, 15), Rect(550, 100, 350, 15),
    Rect(100, 100, 15, 515), Rect(100, 600, 800, 15),
    Rect(885, 100, 15, 515), Rect(250, 400, 150, 100),
    Rect(600, 400, 150, 100), Rect(425, 250, 150, 80),
    Rect(100, 250, 250, 15), Rect(650, 250, 235, 15),
    Rect(400, 100, 15, 70), Rect(580, 100, 15, 70)
]

level_4 = [
    # Периметр (зовнішні стіни)
    Rect(100, 100, 800, 15), Rect(100, 600, 800, 15),
    Rect(100, 100, 15, 515), Rect(885, 100, 15, 515),

    # Центральний заплутаний блок
    Rect(250, 100, 15, 150), Rect(250, 250, 200, 15),
    Rect(450, 180, 15, 150), Rect(350, 350, 15, 150),
    Rect(200, 450, 150, 15), Rect(550, 100, 15, 200),
    
    # Складна "змійка" праворуч
    Rect(550, 300, 20, 15), Rect(750, 200, 15, 250),
    Rect(650, 450, 250, 15), Rect(550, 450, 15, 150),
    Rect(700, 100, 15, 100), Rect(700, 200, 100, 15),

    # Пастки та вузькі проходи зліва
    Rect(100, 350, 150, 15), Rect(200, 200, 15, 100),
    Rect(100, 520, 150, 15), Rect(350, 530, 15, 70),
    
    # Розділювачі в центрі
    Rect(450, 450, 15, 150), Rect(550, 380, 100, 15),
    Rect(450, 350, 150, 15), Rect(550, 200, 50, 15)
]



levels = [level_1, level_2, level_3, level_4]
current_level = 0

WALL_COLOR = (200, 200, 200)
GREEN = (0, 180, 0)
LIGHT_GREEN = (0, 220, 0)
GOLD = (255, 215, 0)

state = "menu"
running = True

while running:
    for e in event.get():
        if e.type == QUIT:
            running = False

        if state == "menu" and e.type == MOUSEBUTTONDOWN:
            if button_rect.collidepoint(e.pos):
                state = "game"

        if state == "win" and e.type == MOUSEBUTTONDOWN:
            state = "menu"
            current_level = 0
            player.rect.topleft = (800, 550)

    if state == "menu":
        play_music(MENU_MUSIC)

        window.blit(bg_menu, (0, 0))
        color = LIGHT_GREEN if button_rect.collidepoint(mouse.get_pos()) else GREEN
        draw.rect(window, color, button_rect, border_radius=20)
        text = font_main.render("START", True, (255, 255, 255))
        window.blit(text, text.get_rect(center=button_rect.center))

    elif state == "game":
        play_music(GAME_MUSIC)

        player.update(levels[current_level])

        if current_level == 2:
            enemy.update()
            if player.rect.colliderect(enemy.rect):
                player.rect.topleft = (800, 550)

        if player.rect.colliderect(finish_rect):
            if current_level < len(levels) - 1:
                current_level += 1
                player.rect.topleft = (800, 550)
            else:
                state = "win"

        window.blit(bg_game, (0, 0))
        for wall in levels[current_level]:
            draw.rect(window, WALL_COLOR, wall)

        draw.rect(window, GOLD, finish_rect)
        player.draw(window)

        if current_level == 2:
            enemy.draw(window)

        lvl_txt = font_main.render(f"Level: {current_level + 1}", True, (255, 255, 255))
        window.blit(lvl_txt, (10, 10))

    elif state == "win":
        play_music(WIN_MUSIC)

        window.fill((0, 150, 0))
        win_text = font_win.render("You Win!", True, (255, 255, 255))
        retry_text = font_main.render("Click to Menu", True, (255, 255, 255))
        window.blit(win_text, win_text.get_rect(center=(500, 300)))
        window.blit(retry_text, retry_text.get_rect(center=(500, 450)))

    display.update()
    clock.tick(60)

mixer.music.stop()
quit()