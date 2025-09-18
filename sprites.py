import time

import pygame
from config import *
import math
import random


class Spritesheet:
    def __init__(self, file):
        self.sheet = pygame.image.load(file).convert()

    def get_sprite(self, x, y, width, height):
        sprite = pygame.Surface([width,height])
        sprite.blit(self.sheet, (0,0), (x, y, width, height))
        sprite.set_colorkey(BLACK)
        return sprite


class Player(pygame.sprite.Sprite):
    def __init__(self, game, x, y):

        self.game = game
        self._layer = PLAYER_LAYER
        self.groups = self.game.all_sprites, self.game.the_player
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.x_change = 0
        self.y_change = 0

        #variable setup for animations
        self.direction = 'down'
        self.ani_loop = 1

        self.image = self.game.MC1.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

    def update(self):
        self.movement()
        self.animate()
        self.hit_pickle()
        self.exit_1()
        self.hit_enemy_attack()

        self.rect.x += self.x_change
        self.collide_blocks('x')
        self.rect.y += self.y_change
        self.collide_blocks('y')

        self.x_change = 0
        self.y_change = 0

    def movement(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            for sprite in self.game.all_sprites:
                sprite.rect.x += PLAYER_SPEED
            self.x_change -= PLAYER_SPEED
            self.direction = 'left'
        if keys[pygame.K_RIGHT]:
            for sprite in self.game.all_sprites:
                sprite.rect.x -= PLAYER_SPEED
            self.x_change += PLAYER_SPEED
            self.direction = 'right'
        if keys[pygame.K_UP]:
            for sprite in self.game.all_sprites:
                sprite.rect.y += PLAYER_SPEED
            self.y_change -= PLAYER_SPEED
            self.direction = 'up'
        if keys[pygame.K_DOWN]:
            for sprite in self.game.all_sprites:
                sprite.rect.y -= PLAYER_SPEED
            self.y_change += PLAYER_SPEED
            self.direction = 'down'

    def collide_blocks(self, direction):
        if direction == 'x':
            hits = pygame.sprite.spritecollide(self, self.game.blocks, False)
            if hits:
                if self.x_change > 0:
                    self.rect.x = hits[0].rect.left - self.rect.width
                    for sprite in self.game.all_sprites:
                        sprite.rect.x += PLAYER_SPEED
                if self.x_change < 0:
                    self.rect.x = hits[0].rect.right
                    for sprite in self.game.all_sprites:
                        sprite.rect.x -= PLAYER_SPEED
        if direction == 'y':
            hits = pygame.sprite.spritecollide(self, self.game.blocks, False)
            if hits:
                if self.y_change > 0:
                    self.rect.y = hits[0].rect.top - self.rect.height
                    for sprite in self.game.all_sprites:
                        sprite.rect.y += PLAYER_SPEED
                if self.y_change < 0:
                    self.rect.y = hits[0].rect.bottom
                    for sprite in self.game.all_sprites:
                        sprite.rect.y -= PLAYER_SPEED

    def hit_pickle(self):
        hits = pygame.sprite.spritecollide(self, self.game.enemies, False)
        if hits:
            self.game.hit_pickle_game()


    def hit_enemy_attack(self):
        hits = pygame.sprite.spritecollide(self, self.game.enemy_attacks, False)
        if hits:
            self.kill()
            self.game.death()

    def exit_1(self):
        hits = pygame.sprite.spritecollide(self, self.game.exit1, False)
        if hits:
            self.kill()
            self.game.map2()


    def animate(self):
        downs = [
            self.game.MC1.get_sprite(0, 0, self.width, self.height),
            self.game.MC2.get_sprite(0, 0, self.width, self.height),
            self.game.MC3.get_sprite(0, 0, self.width, self.height)
                ]
        ups = [
            self.game.MC10.get_sprite(0, 0, self.width, self.height),
            self.game.MC11.get_sprite(0, 0, self.width, self.height),
            self.game.MC12.get_sprite(0, 0, self.width, self.height)
                ]
        lefts = [
            self.game.MC7.get_sprite(8, 0, self.width-12, self.height),
            self.game.MC8.get_sprite(8, 0, self.width-12, self.height),
            self.game.MC9.get_sprite(8, 0, self.width-12, self.height)
                ]
        rights = [
            self.game.MC4.get_sprite(8, 0, self.width-12, self.height),
            self.game.MC5.get_sprite(8, 0, self.width-12, self.height),
            self.game.MC6.get_sprite(8, 0, self.width-12, self.height)
                ]
        if self.direction == "down":
            if self.y_change == 0:
                self.image = downs[0]
            else:
                self.image = downs[math.floor(self.ani_loop)]
                self.ani_loop += 0.07
                if self.ani_loop >= 3:
                    self.ani_loop = 1
        if self.direction == "up":
            if self.y_change == 0:
                self.image = ups[0]
            else:
                self.image = ups[math.floor(self.ani_loop)]
                self.ani_loop += 0.07
                if self.ani_loop >= 3:
                    self.ani_loop = 1
        if self.direction == "left":
            if self.x_change == 0:
                self.image = lefts[0]
            else:
                self.image = lefts[math.floor(self.ani_loop)]
                self.ani_loop += 0.07
                if self.ani_loop >= 3:
                    self.ani_loop = 1
        if self.direction == "right":
            if self.x_change == 0:
                self.image = rights[0]
            else:
                self.image = rights[math.floor(self.ani_loop)]
                self.ani_loop += 0.07
                if self.ani_loop >= 3:
                    self.ani_loop = 1

class Pickle1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = ENEMY_LAYER
        self.groups = self.game.all_sprites, self.game.enemies
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Pickle1.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class BattlePickle1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = ENEMY_LAYER
        self.groups = self.game.all_sprites, self.game.battle_enemies
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.ani_loop2 = 0

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Pickle1Battle.get_sprite(0, 0, self.width*2, self.height*2)
        self.image.set_colorkey((WHITE))

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

    def update(self):
        self.pickle_animate()

    def pickle_animate(self):
        sprites = [
            self.game.Pickle1Battle.get_sprite(0, 0, self.width*2, self.height*2),
            self.game.Pickle1Battle2.get_sprite(0, 0, self.width*2, self.height*2)
        ]
        self.image = sprites[math.floor(self.ani_loop2)]
        self.image.set_colorkey((WHITE))
        self.ani_loop2 += 0.07
        if self.ani_loop2 >= 2:
            self.ani_loop2 = 0

class Water(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.water.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class Blue_Invis_Boundary(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.L_BLUE.get_sprite(1, 1, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class Neg_Water(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = NEG_GROUND_LAYER
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.water.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class House(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.House.get_sprite(0, 0, self.width*2, self.height*2)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class TREE(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites, self.game.blocks
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Tree.get_sprite(0, 0, self.width-2, self.height-2)
        self.image.set_colorkey((WHITE))

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Grass(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = GROUND_LAYER
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.grass.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Bridge_Start(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = BLOCK_LAYER
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Bridge.get_sprite(0, 0, self.width, self.height*6)
        self.image.set_colorkey((WHITE))

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class LogDisplay(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = DISPLAY_LAYER
        self.groups = self.game.all_sprites, self.game.displays
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.WhiteBG.get_sprite(0, 0, 528, 424)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class LogDisplayText1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = DISPLAY_TEXT_LAYER
        self.groups = self.game.all_sprites, self.game.displayTexts
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x*dfsize
        self.y = y*dfsize
        self.text = ('Enemy 1: ' + enemies_defeated[0])
        self.font = self.game.font
        self.image = self.font.render(self.text, True, (RED))
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.x, self.y)

class LogDisplayText2(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = DISPLAY_TEXT_LAYER
        self.groups = self.game.all_sprites, self.game.displayTexts
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x*dfsize
        self.y = y*dfsize
        self.text = self.text = ('Enemy 3: ' + enemies_defeated[2])
        self.font = self.game.font
        self.image = self.font.render(self.text, True, (RED))
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.x, self.y)

class LogDisplayText3(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = DISPLAY_TEXT_LAYER
        self.groups = self.game.all_sprites, self.game.displayTexts
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x*dfsize
        self.y = y*dfsize
        self.text = self.text = ('Enemy 2: ' + enemies_defeated[1])
        self.font = self.game.font
        self.image = self.font.render(self.text, True, (RED))
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.x, self.y)

class LogDisplayText4(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = DISPLAY_TEXT_LAYER
        self.groups = self.game.all_sprites, self.game.displayTexts
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x*dfsize
        self.y = y*dfsize
        self.text = self.text = ('Enemy 4: ' + enemies_defeated[3])
        self.font = self.game.font
        self.image = self.font.render(self.text, True, (RED))
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.x, self.y)

class LogDisplayText5(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = DISPLAY_TEXT_LAYER
        self.groups = self.game.all_sprites, self.game.displayTexts
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x*dfsize
        self.y = y*dfsize
        self.text = 'ENEMY LOG'
        self.font = self.game.font
        self.image = self.font.render(self.text, True, (RED))
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.x, self.y)


class Exit1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self._layer = ENEMY_LAYER
        self.game = game
        self.groups = self.game.all_sprites, self.game.exit1
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x * dfsize
        self.y = y * dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Portal1.get_sprite(0, 0, self.width, self.height)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Entrance1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self._layer = ENEMY_LAYER
        self.game = game
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x * dfsize
        self.y = y * dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Portal2.get_sprite(0, 0, self.width, self.height)
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class Button:
    def __init__ (self, x, y, width, height, foreground, background, content, fontsize):
        self.font = pygame.font.Font('fonts/OpenSans-Bold.ttf', dfsize)

        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.content = content

        self.fg = foreground
        self.bg = background

        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(self.bg)
        self.rect = self.image.get_rect()

        self.rect.x = self.x
        self.rect.y = self.y

        self.text = self.font.render(self.content, True, self.fg)
        self.text_rect = self.text.get_rect(center=(self.width/2, self.height/2))
        self.image.blit(self.text, self.text_rect)

    def is_pressed(self, pos, pressed):
        if self.rect.collidepoint(pos):
            if pressed[0]:
                return True
            return False
        return False

class attack(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = SWORD_LAYER
        self.groups = self.game.all_sprites, self.game.attacks
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x
        self.y = y
        self.width = dfsize
        self.height = dfsize

        self.ani_loop3 = 0

        self.image = self.game.Sword.get_sprite(1, 1, 24, 24)
        self.image.set_colorkey((WHITE))
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

    def update(self):
        self.animate()
        self.collide()

    def collide(self):
        self.game.sword_hit = pygame.sprite.spritecollide(self, self.game.battle_enemies, False)

    def animate(self):
        direction = self.game.player.direction
        lefts = [
            self.game.Sword.get_sprite(1, 33, 31, 24),
            self.game.Sword.get_sprite(33, 33, 31, 24),
            self.game.Sword.get_sprite(65, 33, 31, 24),
            self.game.Sword.get_sprite(97, 33, 30, 24),
            self.game.Sword.get_sprite(129, 33, 30, 24)

        ]
        downs = [
            self.game.Sword.get_sprite(1, 65, 24, 24),
            self.game.Sword.get_sprite(33, 65, 24, 24),
            self.game.Sword.get_sprite(65, 65, 24, 24),
            self.game.Sword.get_sprite(97, 65, 24, 24),
            self.game.Sword.get_sprite(129, 65, 24, 24)
        ]
        rights = [
            self.game.Sword.get_sprite(1, 1, 24, 24),
            self.game.Sword.get_sprite(33, 1, 24, 24),
            self.game.Sword.get_sprite(65, 1, 24, 24),
            self.game.Sword.get_sprite(97, 1, 24, 24),
            self.game.Sword.get_sprite(129, 1, 24, 24)
        ]
        ups = [
            self.game.Sword.get_sprite(1, 97, 24, 30),
            self.game.Sword.get_sprite(33, 97, 24, 30),
            self.game.Sword.get_sprite(65, 97, 24, 30),
            self.game.Sword.get_sprite(97, 97, 24, 30),
            self.game.Sword.get_sprite(129, 97, 24, 30)
        ]
        if direction == 'up':
            self.image = ups[math.floor(self.ani_loop3)]
            self.image.set_colorkey((WHITE))
            self.ani_loop3 += 0.5
            if self.ani_loop3 >= 5:
                self.kill()
                self.ani_loop3 = 0
        if direction == 'left':
            self.image = lefts[math.floor(self.ani_loop3)]
            self.image.set_colorkey((WHITE))
            self.ani_loop3 += 0.5
            if self.ani_loop3 >= 5:
                self.kill()
                self.ani_loop3 = 0
        if direction == 'right':
            self.image = rights[math.floor(self.ani_loop3)]
            self.image.set_colorkey((WHITE))
            self.ani_loop3 += 0.5
            if self.ani_loop3 >= 5:
                self.kill()
                self.ani_loop3 = 0
        if direction == 'down':
            self.image = downs[math.floor(self.ani_loop3)]
            self.image.set_colorkey((WHITE))
            self.ani_loop3 += 0.5
            if self.ani_loop3 >= 5:
                self.kill()
                self.ani_loop3 = 0

class LoadingBar(pygame.sprite.Sprite):
    def __init__(self, game):
        self._layer = DISPLAY_LAYER
        self.game = game
        self.groups = self.game.all_sprites, self.game.displays, self.game.loadingbar
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.image = self.game.Health_Bar.get_sprite(0, 0, 480, dfsize)
        self.image.set_colorkey((WHITE))
        self.rect = self.image.get_rect(center=(480, 96))

        self.image = self.game.Bar.get_sprite(0, 0, (self.game.health/self.game.original_health)*480, dfsize)
        self.image.set_colorkey((WHITE))
        self.rect = self.image.get_rect(midleft=(240, 96))

        self.dead = False

class LoadingBarBorder(pygame.sprite.Sprite):
    def __init__(self, game):
        self._layer = DISPLAY_LAYER
        self.game = game
        self.groups = self.game.all_sprites, self.game.displays, self.game.loadingbar
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.image = self.game.Health_Bar.get_sprite(0, 0, 480, dfsize)
        self.image.set_colorkey((WHITE))
        self.rect = self.image.get_rect(center=(480, 96))

class PickleAttack(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self._layer = ENEMY_LAYER
        self.game = game
        self.groups = self.game.all_sprites, self.game.enemy_attacks
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Pickle1.get_sprite(3, 5, 21, 27)
        self.image.set_colorkey((BLACK))
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.x_change = 0

    def update(self):
        self.movement()
        self.rect.x += self.x_change

        self.x_change = 0

    def movement(self):
        self.x_change -= PLAYER_SPEED*2.5
        if self.rect.x <=0:
            self.rect.x = 960
            self.rect.y = random.randint(0,640)

class PickleAttack2(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self._layer = ENEMY_LAYER
        self.game = game
        self.groups = self.game.all_sprites, self.game.enemy_attacks
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Pickle1.get_sprite(3, 5, 21, 27)
        self.image.set_colorkey((BLACK))
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.x_change = 0

    def update(self):
        self.movement()
        self.rect.x += self.x_change

        self.x_change = 0

    def movement(self):
        self.x_change += PLAYER_SPEED*2.5
        if self.rect.x >=960:
            self.rect.x = 0
            self.rect.y = random.randint(0,640)

class NPC1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self._layer = ENEMY_LAYER
        self.game = game
        self.groups = self.game.all_sprites, self.game.enemies
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x * dfsize
        self.y = y * dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.Tomato.get_sprite(0, 0, dfsize, dfsize)
        self.image.set_colorkey((BLACK))
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

class TextBox(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = DISPLAY_LAYER
        self.groups = self.game.all_sprites, self.game.displays, self.game.tomatotexts
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*dfsize
        self.y = y*dfsize
        self.width = dfsize
        self.height = dfsize

        self.image = self.game.text_box.get_sprite(0, 0, 640, 96)
        self.image.set_colorkey(WHITE)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class TomatoText(pygame.sprite.Sprite):
    def __init__(self, game, x, y, iteration):
        self.game = game
        self._layer = DISPLAY_TEXT_LAYER
        self.groups = self.game.all_sprites, self.game.displayTexts, self.game.tomatotexts
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = x*dfsize
        self.iteration = iteration
        self.y = y*dfsize
        if self.iteration == 1:
            self.image = self.game.Text1.get_sprite(0, 0, 640, 96)
        else:
            self.image = self.game.Text2.get_sprite(0, 0, 640, 96)

        self.image.set_colorkey(WHITE)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.ani_loop4 = 0

    def update(self):
        self.animate()

    def animate(self):
        texts_it1 = [
            self.game.Text1.get_sprite(0, 0, 640, 96),
            self.game.Text1.get_sprite(0, 96, 640, 96),
            self.game.Text1.get_sprite(0, 192, 640, 96),
            self.game.Text1.get_sprite(0, 288, 640, 96)
        ]
        texts_it2 = [
            self.game.Text2.get_sprite(0, 0, 640, 96),
            self.game.Text2.get_sprite(0, 96, 640, 96),
            self.game.Text2.get_sprite(0, 192, 640, 96),
            self.game.Text2.get_sprite(0, 288, 640, 96)
        ]
        if self.iteration == 1:
            self.image = texts_it1[math.floor(self.ani_loop4)]
            self.image.set_colorkey((WHITE))
            self.ani_loop4 += 0.01
            if self.ani_loop4 >= 4:
                self.game.fight1()
                self.ani_loop4 = 0
        else:
            self.image = texts_it2[math.floor(self.ani_loop4)]
            self.image.set_colorkey((WHITE))
            self.ani_loop4 += 0.01
            if self.ani_loop4 >= 4:
                self.ani_loop4 = 0
                for sprite in self.game.all_sprites:
                    sprite.kill()
                self.game.create_map1again()