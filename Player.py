import pygame
import random

class Player:
    def __init__(self, screen, imgPath, health, scale=0.5):
        self.screen = screen
        self.scale = scale
        self.gameState = ""
        self.cont = False
        
        self.health = health
        self.maxHealth = health
        self.healed = 0
        self.maxHeals = 2
        
        self.posx = 0
        self.posy = 0
        
        self.sprite = pygame.image.load(imgPath)
        self.sprite = pygame.transform.scale_by(self.sprite, self.scale)
        
        self.dmgBuffs = {}
        self.healthBuffs = {}
        self.armor = {}     #delat z value tuple s obrazkem a souradnicema (dmg, imgPath, posx, posy)
        
        self.luck = 30
        
        self.isic = False
        self.stupka = True
        self.magickyPrach = False
        self.petilitr = False
        self.kabat = False
        self.zlatak = False
        self.stoMil = False
        self.palladium = False
        self.kalkulacka = False
        self.portal = False
        self.sigil = False
        
        self.font = "Comic Sans MS"
        self.textSize = 20
        self.healthText = ""
        
        
    def DealDamage(self, damageLow:int, damageHigh: int):
        self.healed = 0
        damage = 0
        for x in self.dmgBuffs:
            damage += self.dmgBuffs[x][0]
            
        return damage + random.randrange(damageLow, damageHigh, 1)
        
    def TakeDamage(self, damage: int):
        for x in self.armor:
            damage -= self.armor[x][0]
        
        if damage > 0:
            self.health -= damage
        
    def Heal(self):
        if (self.healed < self.maxHeals):
            self.healed += 1
            healthToAdd = 0
            for x in self.healthBuffs:
                healthToAdd += self.healthBuffs[x][0]
            
            healthToAdd += random.randrange(20, 40 ,1)
            
            if(self.health + healthToAdd > self.maxHealth):
                self.health = self.maxHealth
            else:
                self.health += healthToAdd
        
    def Draw(self):
        self.screen.blit(self.sprite, (self.posx, self.posy))
        
        for x in self.armor:
            item = pygame.image.load(self.armor[x][1]).convert_alpha()
            self.screen.blit(pygame.transform.scale_by(item, self.armor[x][4]), (self.posx + self.sprite.get_width()//2 * self.scale + self.armor[x][2], self.posy + self.sprite.get_height()//2 * self.scale + self.armor[x][3]))
            
        for x in self.dmgBuffs:
            item = pygame.image.load(self.dmgBuffs[x][1]).convert_alpha()
            self.screen.blit(pygame.transform.scale_by(item, self.dmgBuffs[x][4]), (self.posx + self.sprite.get_width()//2 * self.scale + self.dmgBuffs[x][2], self.posy + self.sprite.get_height()//2 * self.scale + self.dmgBuffs[x][3]))
        
        for x in self.healthBuffs:
            item = pygame.image.load(self.healthBuffs[x][1]).convert_alpha()
            self.screen.blit(pygame.transform.scale_by(item, self.healthBuffs[x][4]), (self.posx + self.sprite.get_width()//2 * self.scale + self.healthBuffs[x][2], self.posy +self.sprite.get_height()//2 * self.scale + self.healthBuffs[x][3]))
        
        #inicializace knihovny
        if(not pygame.font.get_init()):
            pygame.font.init()
        
        self.textFont = pygame.font.SysFont(self.font, self.textSize)
        
        self.healthText = str(self.health) + "/" + str(self.maxHealth)
        if(self.health > 0.6 * self.maxHealth):
            healthText = self.textFont.render(self.healthText, True, "green")
        elif(self.health > 0.25 * self.maxHealth):
            healthText = self.textFont.render(self.healthText, True, "orange")
        else:
            healthText = self.textFont.render(self.healthText, True, "red")
        self.screen.blit(healthText, (self.posx - self.textFont.size(self.healthText)[0]//2 + self.sprite.get_width()//2, 
                                            self.posy + self.sprite.get_height() + self.textFont.size(self.healthText)[1]))
        
    def Align(self, position: str, offsetX=0, offsetY=0):
        match(position):
            case "center":
                self.posx = self.screen.get_size()[0]//2 + offsetX - self.sprite.get_width()//2
                self.posy = self.screen.get_size()[1]//2 + offsetY - self.sprite.get_height()//2
    
    def ChangeLevel(self, level: str, chaneCont=True):
        self.gameState = level
        if(chaneCont):
            self.cont = False


class Boss:
    def __init__(self, screen, health, basedmgMult, imgPath, scale=0.5, doubleDmg=50):
        self.screen = screen
        self.health = health
        self.maxHealth = health
        self.baseDmgMult = basedmgMult
        self.doubleDmg = doubleDmg
        self.doubledDmg = False
        
        
        self.img = pygame.image.load(imgPath)
        self.scale = scale
        self.sprite = pygame.transform.scale_by(self.img, self.scale)
        
        self.font = "Comic Sans MS"
        self.textSize = 20
        self.healthText =""
        
        self.isAlive = True
        self.gaveReward = False
        
    def Draw(self):
        
        self.screen.blit(self.sprite, (self.posx, self.posy))
        
        if(not pygame.font.get_init()):
            pygame.font.init()
        
        self.textFont = pygame.font.SysFont(self.font, self.textSize)
        
        self.healthText = str(self.health) + "/" + str(self.maxHealth)
        if(self.health > 0.6 * self.maxHealth):
            healthText = self.textFont.render(self.healthText, True, "green")
        elif(self.health > 0.25 * self.maxHealth):
            healthText = self.textFont.render(self.healthText, True, "orange")
        else:
            healthText = self.textFont.render(self.healthText, True, "red") 
        self.screen.blit(healthText, (self.posx - self.textFont.size(self.healthText)[0]//2 + self.sprite.get_width()//2,  
                                            self.posy + self.sprite.get_height() + self.textFont.size(self.healthText)[1]))
        
    def Align(self, position: str, offsetX=0, offsetY=0):
        match(position):
            case "center":
                self.posx = self.screen.get_size()[0]//2 + offsetX - self.sprite.get_width()//2
                self.posy = self.screen.get_size()[1]//2 + offsetY - self.sprite.get_height()//2
        
    def TakeDmg(self, damage: int):
        
        self.health -= damage
        
        if self.health <= 0:
            self.isAlive = False
            
        if self.health <= self.doubleDmg and not self.doubledDmg:
            self.baseDmgMult *= 2
            self.doubledDmg = True
        
        
    def DealDmg(self, damage: int):
        return random.randrange(5, 15 ,1) * self.baseDmgMult