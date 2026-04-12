import pygame, os, random, math
from game import PokerGame
from ui import draw_chips

pygame.init()

# ===== SCREEN =====
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()

# ===== LOGIN =====
player_name = ""
typing_name = True

def rgb_neon(t):
    r = int(128 + 127 * math.sin(t))
    g = int(128 + 127 * math.sin(t + 2))
    b = int(128 + 127 * math.sin(t + 4))
    return (r,g,b)

# ===== LOAD IMAGE AUTO =====
def load_image_auto(name):
    for ext in [".png", ".jpg", ".jpeg"]:
        path = os.path.join("assets", name + ext)
        if os.path.exists(path):
            return pygame.image.load(path)
    raise FileNotFoundError(f"Thiếu file: {name}")

# ===== FONT =====
title_font = pygame.font.Font("assets/Bebas-Neue-400.ttf", 80)
font = pygame.font.Font("assets/Roboto-Bold.ttf", 36)
small_font = pygame.font.Font("assets/Roboto-Regular.ttf", 26)

# ===== BACKGROUND =====
bg = pygame.transform.scale(load_image_auto("bg"), (WIDTH, HEIGHT))
bg_rules = pygame.transform.scale(load_image_auto("bg_rules"), (WIDTH, HEIGHT))

def blur(img):
    return pygame.transform.smoothscale(
        pygame.transform.smoothscale(img, (WIDTH//10, HEIGHT//10)),
        (WIDTH, HEIGHT)
    )

bg_blur = blur(bg)

# ===== PARTICLE =====
class Particle:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.size = random.randint(2,5)
        self.speed = random.uniform(0.2,1)

    def update(self):
        self.y -= self.speed
        if self.y < 0:
            self.y = HEIGHT
            self.x = random.randint(0, WIDTH)

    def draw(self):
        pygame.draw.circle(screen,(255,215,0),(int(self.x),int(self.y)),self.size)

particles = [Particle() for _ in range(40)]

# ===== LOAD CARD =====
cards = {}
for f in os.listdir("cards"):
    if f.endswith(".png"):
        img = pygame.image.load(os.path.join("cards",f))
        cards[f.replace(".png","")] = pygame.transform.scale(img,(80,120))

card_back = pygame.transform.scale(pygame.image.load("assets/back.png"),(80,120))

# ===== GAME =====
game = PokerGame()
game.deal_cards()

show = False
raise_amount = 30

input_text = ""
typing = False

state = "menu"
show_rules = False

positions = [
    (WIDTH//2 - 90, HEIGHT - 200),
    (WIDTH//2 - 90, 120),
    (120, HEIGHT//2 - 60),
    (WIDTH - 300, HEIGHT//2 - 60)
]

running = True
clock = pygame.time.Clock()

while running:

    t = pygame.time.get_ticks()/500

    # ===== LOGIN =====
    if typing_name:
        screen.fill((10,10,20))

        title = title_font.render("ENTER YOUR NAME", True, rgb_neon(t))
        screen.blit(title,(WIDTH//2 - title.get_width()//2,150))

        box = pygame.Rect(WIDTH//2 - 200, HEIGHT//2, 400, 60)
        pygame.draw.rect(screen,(255,255,255),box,border_radius=10)

        txt = font.render(player_name,True,(0,0,0))
        screen.blit(txt,(box.x+10,box.y+10))

        hint = small_font.render("PRESS ENTER",True,(200,200,200))
        screen.blit(hint,(WIDTH//2 - hint.get_width()//2,HEIGHT//2+80))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and player_name != "":
                    game.players[0].name = player_name
                    typing_name = False
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                else:
                    if len(player_name) < 12:
                        player_name += event.unicode

        pygame.display.update()
        clock.tick(60)
        continue

    # ================= MENU =================
    if state == "menu":

        screen.blit(bg_blur,(0,0))

        for p in particles:
            p.update()
            p.draw()

        overlay = pygame.Surface((WIDTH,HEIGHT))
        overlay.set_alpha(120)
        overlay.fill((0,0,0))
        screen.blit(overlay,(0,0))

        if show_rules:
            title = title_font.render("RULES",True,(255,215,0))
            screen.blit(title,(WIDTH//2 - title.get_width()//2,100))

            rules = [
                "TEXAS HOLD'EM","CACH CHOI:",
                "Chia 2 la bai rieng","Sau do 5 la bai chung",
                "Nguoi choi ket hop tao nen 5 la bai manh nhat","",
                "THU TU:","Royal Flush","Straight Flush","Four of a Kind",
                "Full House","Flush","Straight","Three of a Kind",
                "Two Pair","One Pair","High Card"
            ]

            y = 200
            for r in rules:
                screen.blit(small_font.render(r,True,(255,255,255)),(120,y))
                y += 30

            back_btn = pygame.Rect(WIDTH//2-80,HEIGHT-120,160,50)
            pygame.draw.rect(screen,(200,200,200),back_btn,border_radius=10)
            screen.blit(font.render("BACK",True,(0,0,0)),(back_btn.x+30,back_btn.y+10))

        else:
            title = title_font.render("POKER GAME",True,(255,215,0))
            screen.blit(title,(WIDTH//2 - title.get_width()//2,100))

            play_btn = pygame.Rect(WIDTH//2-100,250,200,60)
            rule_btn = pygame.Rect(WIDTH//2-100,330,200,60)

            pygame.draw.rect(screen,(220,220,220),play_btn,border_radius=10)
            pygame.draw.rect(screen,(220,220,220),rule_btn,border_radius=10)

            screen.blit(font.render("PLAY",True,(0,0,0)),(play_btn.x+55,play_btn.y+10))
            screen.blit(font.render("RULES",True,(0,0,0)),(rule_btn.x+40,rule_btn.y+10))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx,my = pygame.mouse.get_pos()

                if show_rules:
                    if back_btn.collidepoint(mx,my):
                        show_rules = False
                else:
                    if play_btn.collidepoint(mx,my):
                        state = "game"
                    if rule_btn.collidepoint(mx,my):
                        show_rules = True

        pygame.display.update()
        continue

    # ================= GAME (GIỮ NGUYÊN CODE M) =================
    screen.fill((20,100,170))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if typing:
                if event.key == pygame.K_RETURN:
                    if input_text.isdigit():
                        raise_amount = int(input_text)
                    input_text = ""
                    typing = False

                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]

                else:
                    if event.unicode.isdigit():
                        input_text += event.unicode

            if event.key == pygame.K_ESCAPE:
                running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx,my = pygame.mouse.get_pos()

            if game.winner_text != "":
                game.deal_cards()
                show = False
                continue

            input_box = pygame.Rect(WIDTH//2 + 80, HEIGHT//2 + 260, 120, 40)
            if input_box.collidepoint(mx,my):
                typing = True
            else:
                typing = False

            if WIDTH//2 - 200 < mx < WIDTH//2 - 80 and HEIGHT//2 + 130 < my < HEIGHT//2 + 180:
                show = False
                game.deal_cards()

            if WIDTH//2 - 60 < mx < WIDTH//2 + 60 and HEIGHT//2 + 130 < my < HEIGHT//2 + 180:
                if game.stage == "preflop": game.flop()
                elif game.stage == "flop": game.turn()
                elif game.stage == "turn": game.river()

            if WIDTH//2 - 60 < mx < WIDTH//2 + 60 and HEIGHT//2 + 200 < my < HEIGHT//2 + 250:
                bet_amount = 10
                game.current_bet = bet_amount
                game.pot += game.players[0].bet(bet_amount)
                game.bot_turn()

            if WIDTH//2 + 80 < mx < WIDTH//2 + 200 and HEIGHT//2 + 200 < my < HEIGHT//2 + 250:
                game.current_bet = raise_amount
                game.pot += game.players[0].bet(raise_amount)
                game.bot_turn()

            if WIDTH//2 + 220 < mx < WIDTH//2 + 270 and HEIGHT//2 + 200 < my < HEIGHT//2 + 250:
                raise_amount += 10

            if WIDTH//2 + 280 < mx < WIDTH//2 + 330 and HEIGHT//2 + 200 < my < HEIGHT//2 + 250:
                if raise_amount > 10:
                    raise_amount -= 10

            if WIDTH//2 - 200 < mx < WIDTH//2 - 80 and HEIGHT//2 + 200 < my < HEIGHT//2 + 250:
                game.players[0].fold = True

            if WIDTH//2 + 80 < mx < WIDTH//2 + 200 and HEIGHT//2 + 130 < my < HEIGHT//2 + 180:
                show = True
                game.determine_winner()

    # ===== DRAW TABLE =====
    table = pygame.Rect(WIDTH*0.1,HEIGHT*0.15,WIDTH*0.8,HEIGHT*0.65)
    pygame.draw.ellipse(screen,(20,100,170),table)
    pygame.draw.ellipse(screen,(10,60,120),table,8)

    x = WIDTH//2 - len(game.community)*45
    for c in game.community:
        screen.blit(cards[c],(x,HEIGHT//2 - 60))
        x += 90

    for i,p in enumerate(game.players):
        px,py = positions[i]
        x = px

        for c in p.hand:
            img = cards[c] if (not p.is_bot or show) else card_back
            screen.blit(img,(x,py))
            x += 90

        draw_chips(screen,font,px,py+160,p.chips)
        screen.blit(font.render(p.name,True,(255,255,255)),(px,py+130))

    def btn(x,y,w,h,text):
        pygame.draw.rect(screen,(200,200,200),(x,y,w,h),border_radius=10)
        screen.blit(font.render(text,True,(0,0,0)),(x+10,y+10))

    btn(WIDTH//2 - 200, HEIGHT//2 + 130,120,50,"NEW")
    btn(WIDTH//2 - 60, HEIGHT//2 + 130,120,50,"NEXT")
    btn(WIDTH//2 + 80, HEIGHT//2 + 130,120,50,"SHOW")

    btn(WIDTH//2 - 60, HEIGHT//2 + 200,120,50,"CALL")
    btn(WIDTH//2 + 80, HEIGHT//2 + 200,120,50,"RAISE")

    btn(WIDTH//2 + 220, HEIGHT//2 + 200,50,50,"+")
    btn(WIDTH//2 + 280, HEIGHT//2 + 200,50,50,"-")

    btn(WIDTH//2 - 200, HEIGHT//2 + 200,120,50,"FOLD")

    input_box = pygame.Rect(WIDTH//2 + 80, HEIGHT//2 + 260, 120, 40)
    pygame.draw.rect(screen,(255,255,255),input_box,border_radius=8)

    display_text = input_text if typing else str(raise_amount)
    screen.blit(small_font.render(display_text,True,(0,0,0)),
                (input_box.x+10,input_box.y+5))

    screen.blit(small_font.render("RAISE $",True,(255,255,255)),
                (input_box.x - 100, input_box.y+5))

    if game.winner_text != "":
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0,0,0))
        screen.blit(overlay, (0,0))

        win_text = title_font.render(game.winner_text, True, (255,215,0))
        screen.blit(win_text,
            (WIDTH//2 - win_text.get_width()//2,
             HEIGHT//2 - 50)
        )

    pygame.display.update()
    clock.tick(60)

pygame.quit()