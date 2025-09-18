import pygame
from sprites import *
from config import *
import sys
import random
import time

#required pygame initiation functions
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        self.clock = pygame.time.Clock()
        #Borrowed this font. This is the only thing in the entire project that was not hand-made.
        #The full liscense giving complete access to any and all use is the the the game folder.
        #This font was obtained from: https://www.fontsquirrel.com
        #As far as I am aware, all credit for this work goes to Apache.org,
        #who I commend on their vast collection of free, open-source code/projects
        self.font = pygame.font.Font('fonts/OpenSans-Bold.ttf', dfsize)
        self.running = True

        #load all sprites
        self.grass = Spritesheet('img/Environment/Grass.png')
        self.water = Spritesheet('img/Environment/Water.png')
        self.intro_background = pygame.image.load('./img/BG Images/StartBG.PNG')
        self.RIPBG = pygame.image.load('./img/BG Images/Ded.png')
        self.WhiteBG = Spritesheet('./img/Colors/WHITE.png')
        self.Tree = Spritesheet('img/Environment/Tree.png')
        self.House = Spritesheet('img/Environment/House.png')
        self.L_BLUE = Spritesheet('img/Colors/L_BLUE.PNG')
        self.Portal1 = Spritesheet('img/Portals/Portal1.png')
        self.Portal2 = Spritesheet('img/Portals/Portal2.png')
        self.Health_Bar = Spritesheet('img/UI/loading_bar.png')
        self.Bar = Spritesheet('img/UI/bar.png')
        self.Tomato = Spritesheet('img/NPCs/NPC1_TOMATO.png')
        self.text_box = Spritesheet('img/UI/text_box.png')
        self.Text1 = Spritesheet('img/NPCs/TomatoText1.png')
        self.Text2 = Spritesheet('img/NPCs/TomatoText2.png')
        self.Bridge = Spritesheet('img/Environment/Bridge.png')

        self.Sword = Spritesheet('img/Attacks/SwordSpritesheet.png')

        self.Pickle1 = Spritesheet('img/Pickles/Pickle1.png')
        self.Pickle1Battle = Spritesheet('img/Pickles/Pickle1Battle.png')
        self.Pickle1Battle2 = Spritesheet('img/Pickles/Pickle1Battle2.png')

        self.MC1 = Spritesheet('img/MC/MC1.png')
        self.MC2 = Spritesheet('img/MC/MC2.png')
        self.MC3 = Spritesheet('img/MC/MC3.png')
        self.MC4 = Spritesheet('img/MC/MC4.png')
        self.MC5 = Spritesheet('img/MC/MC5.png')
        self.MC6 = Spritesheet('img/MC/MC6.png')
        self.MC7 = Spritesheet('img/MC/MC7.png')
        self.MC8 = Spritesheet('img/MC/MC8.png')
        self.MC9 = Spritesheet('img/MC/MC9.png')
        self.MC10 = Spritesheet('img/MC/MC10.png')
        self.MC11 = Spritesheet('img/MC/MC11.png')
        self.MC12 = Spritesheet('img/MC/MC12.png')

    def new_game(self):
        self.playing = True

        #load sprite groups
        self.all_sprites = pygame.sprite.LayeredUpdates()
        self.blocks = pygame.sprite.LayeredUpdates()
        self.enemies = pygame.sprite.LayeredUpdates()
        self.attacks = pygame.sprite.LayeredUpdates()
        self.displays = pygame.sprite.LayeredUpdates()
        self.displayTexts = pygame.sprite.LayeredUpdates()
        self.exit1 = pygame.sprite.LayeredUpdates()
        self.battle_enemies = pygame.sprite.LayeredUpdates()
        self.loadingbar = pygame.sprite.LayeredUpdates()
        self.enemy_attacks = pygame.sprite.LayeredUpdates()
        self.tomatotexts = pygame.sprite.LayeredUpdates()
        self.the_player = pygame.sprite.LayeredUpdates()

        #set booleans
        self.create_map1()
        self.g_pressed = False
        self.in_battle1 = False
        self.sword_hit = False
        self.victory1 = False
        self.afterfight1 = False

    def create_map1(self):
        for i, row in enumerate(tilemap1):
            for j, column in enumerate(row):
                if column == ".":
                    Grass(self, j, i)
                if column == "*":
                    Blue_Invis_Boundary(self, j, i)
                if column == "R":
                    Neg_Water(self, j, i)
                if column == "S":
                    Bridge_Start(self, j, i)
                    Grass(self, j, i)
                if column == "W":
                    Water(self, j, i)
                if column == "P":
                    self.player = Player(self, j, i)
                    Grass(self, j, i)
                if column == "1":
                    Pickle1(self, j, i)
                    Grass(self, j, i)
                if column == "T":
                    TREE(self, j, i)
                    Grass(self, j, i)
                if column == "H":
                    House(self, j, i)
                    Grass(self, j, i)
                if column == "E":
                    Exit1(self, j, i)
                    Grass(self, j, i)
                if column == 'N':
                    NPC1(self, j, i)
                    Grass(self, j, i)

    def create_map1again(self):
        for i, row in enumerate(tilemap1again):
            for j, column in enumerate(row):
                if column == ".":
                    Grass(self, j, i)
                if column == "*":
                    Blue_Invis_Boundary(self, j, i)
                if column == "R":
                    Neg_Water(self, j, i)
                if column == "S":
                    Bridge_Start(self, j, i)
                    Grass(self, j, i)
                if column == "W":
                    Water(self, j, i)
                if column == "P":
                    self.player = Player(self, j, i)
                    Grass(self, j, i)
                if column == "1":
                    Pickle1(self, j, i)
                    Grass(self, j, i)
                if column == "T":
                    TREE(self, j, i)
                    Grass(self, j, i)
                if column == "H":
                    House(self, j, i)
                    Grass(self, j, i)
                if column == "E":
                    Exit1(self, j, i)
                    Grass(self, j, i)
                if column == 'N':
                    NPC1(self, j, i)
                    Grass(self, j, i)

    def create_map2(self):
        for i, row in enumerate(tilemap2):
            for j, column in enumerate(row):
                if column == ".":
                    Grass(self, j, i)
                if column == "*":
                    Blue_Invis_Boundary(self, j, i)
                if column == 'P':
                    Entrance1(self, j, i)
                    Grass(self, j, i)
                    Player(self, j, i)

    def create_battlemap1(self):
        for i, row in enumerate(battlemap1):
            for j, column in enumerate(row):
                if column == ".":
                    Grass(self, j, i)
                if column == "P":
                    self.player = Player(self, j, i)
                    Grass(self, j, i)
                if column == "*":
                    Blue_Invis_Boundary(self, j, i)
                if column == "I":
                    BattlePickle1(self, j, i)
                    Grass(self, j, i)
                if column == "A":
                    PickleAttack(self, j, random.randint(1,20))
                    Grass(self, j, i)
                if column == "B":
                    PickleAttack2(self, j, random.randint(1,20))
                    Grass(self, j, i)

    def events(self):
        #decrease enemy health and end battle when at 0
        if self.sword_hit:
            self.health = self.health-0.3
            self.sword_hit = False
            if self.health <=0:
                if self.in_battle1:
                    self.after_fight1()

        if self.in_battle1:
            for sprite in self.loadingbar:
                sprite.kill()
            LoadingBar(self)
            LoadingBarBorder(self)


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.playing = False
                self.running = False
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_g:
                    if self.g_pressed:
                        self.g_pressed = False
                    else:
                        self.g_pressed = True
                    if self.g_pressed:
                        LogDisplay(self, 6, 3)
                        LogDisplayText1(self, 7, 6)
                        LogDisplayText2(self, 7, 11)
                        LogDisplayText3(self, 10.5, 8.5)
                        LogDisplayText4(self, 10.5, 13.5)
                        LogDisplayText5(self, 14, 4)
                    else:
                        for sprite in self.displays:
                            sprite.kill()
                        for sprite in self.displayTexts:
                            sprite.kill()
            #sword input
            if event.type == pygame.KEYUP:
                if self.in_battle1:
                    if event.key == pygame.K_SPACE:
                        if self.player.direction == 'up':
                            attack(self, self.player.rect.x, self.player.rect.y-26)
                        if self.player.direction == 'down':
                            attack(self, self.player.rect.x, self.player.rect.y+26)
                        if self.player.direction == 'left':
                            attack(self, self.player.rect.x-28 , self.player.rect.y)
                        if self.player.direction == 'right':
                            attack(self, self.player.rect.x+17, self.player.rect.y)

    def update(self):

        self.all_sprites.update()

    def draw(self):
        self.screen.fill(L_BLUE)

        self.all_sprites.draw(self.screen)
        self.clock.tick(FPS)
        pygame.display.update()

    def intro_screen(self):
        intro = True

        title = self.font.render('Pickle Quest', True, BLACK)
        title_rect = title.get_rect(x=10, y=10)

        play_button = Button(10, 50, 100, 50, WHITE, BLACK, 'Play', dfsize)

        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    intro = False
                    self.running = False
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if play_button.is_pressed(mouse_pos, mouse_pressed):
                intro = False
            self.screen.blit(self.intro_background, (0,0))
            self.screen.blit(title, title_rect)
            self.screen.blit(play_button.image, play_button.rect)
            self.clock.tick(FPS)
            pygame.display.update()



    def death(self):
        end_text = self.font.render('RIP BOZO', True, RED)
        end_text_rect = end_text.get_rect(center=(220, 40))

        retry_button = Button(500, 420, 120, 50, WHITE, BLACK, 'Retry!', dfsize)

        for sprite in self.all_sprites:
            sprite.kill()

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            mouse = pygame.mouse.get_pos()
            mouse_press = pygame.mouse.get_pressed()

            if retry_button.is_pressed(mouse, mouse_press):
                self.new_game()
                self.main()
                for sprite in self.all_sprites:
                    sprite.kill()

                self.fight1()


            self.screen.blit(self.RIPBG, (0,0))
            self.screen.blit(end_text, end_text_rect)
            self.screen.blit(retry_button.image, retry_button.rect)
            self.clock.tick(FPS)
            pygame.display.update()

    def main(self):
        while self.playing:
            self.events()
            self.update()
            self.draw()

    def fight1(self):
        for sprite in self.all_sprites:
            sprite.kill()

        self.all_sprites.draw(self.screen)
        self.clock.tick(FPS)


        self.create_battlemap1()
        self.in_battle1 = True
        self.health = 100
        self.original_health = 100
        self.sword_hit = False
        if self.in_battle1:
            if self.victory1:
                self.in_battle1 = False


    def map2(self):
        for sprite in self.all_sprites:
            sprite.kill()

        self.all_sprites.draw(self.screen)
        self.clock.tick(FPS)

        self.create_map2()

    def after_fight1(self):
        self.in_battle1 = False
        enemies_defeated.insert(0, 'The Wacko')
        for sprite in self.all_sprites:
            sprite.kill()
        self.create_map1again()
        self.after_fight1 = True

    def hit_pickle_game(self):
        if enemies_defeated[0] == '??':
            for sprite in self.the_player:
                sprite.kill()
            TextBox(self, 1, 16)
            TomatoText(self, 1.5, 16, 1)
        else:
            for sprite in self.the_player:
                sprite.kill()
            TextBox(self, 1, 16)
            TomatoText(self, 1.5, 16, 2)







g = Game()
g.intro_screen()
g.new_game()
while g.running:
    g.main()

pygame.quit()
sys.exit()