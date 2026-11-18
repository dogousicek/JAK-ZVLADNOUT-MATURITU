import pygame
import random

class Button:
    def __init__(self, screen, posx: int, posy: int, width: int, height: int, text: str, color=(200, 200, 200), hoverColor=(170, 170, 170), font="Comic Sans MS", 
                 textSize=30, textColor=(0,0,0), isActive=False, isClickable=True, unClickableColor=(70, 70, 70)):
        self.screen = screen
        
        self.posx = posx
        self.posy = posy
        
        self.width = width
        self.height = height
        
        self.isActive = isActive
        self.isClickable = isClickable
        
        self.text = text
        self.font = font
        self.textSize = textSize
        self.textColor = textColor
        self.textFont = pygame.font.SysFont(self.font, self.textSize)
        
        self.color = color
        self.hoverColor = hoverColor
        self.unClickableColor = unClickableColor
        
        self.clicked = False
    
    def Draw(self):
        #definice obdelniku tlacitka
        btnRect = pygame.Rect(self.posx, self.posy, self.width, self.height)
        
        #vykresleni barvy podle toho jestli je mys na tlacitku
        if (self.isClickable and self.isActive and self.posx <= pygame.mouse.get_pos()[0] <= (self.posx + self.width) 
            and self.posy <= pygame.mouse.get_pos()[1] <= (self.posy + self.height)):
            
            pygame.draw.rect(self.screen, self.hoverColor, btnRect)
            
        elif (self.isActive and self.isClickable):
            pygame.draw.rect(self.screen, self.color, btnRect)
            
        elif (self.isActive and not self.isClickable):
            pygame.draw.rect(self.screen, self.unClickableColor, btnRect)
        
        
        if(self.isActive):
        #renderovani textu na tlacitku
            
            #inicializace knihovny
            if(not pygame.font.get_init()):
                pygame.font.init()
            
            textToRender = self.textFont.render(self.text, True, self.textColor) 
            
            self.screen.blit(textToRender, (self.posx - self.textFont.size(self.text)[0]//2 + self.width//2, 
                                            self.posy + self.height//2 - self.textFont.size(self.text)[1]//2))  #zarovnani textu na stred tlacitka
            
    #zarovnani na stred
    def Align(self, position, offsetX=0, offsetY=0):
        match(position):
            case "center":
                self.posx = self.screen.get_size()[0]//2 + offsetX - self.width//2
                self.posy = self.screen.get_size()[1]//2 + offsetY - self.height//2
            
            case "leftDown":
                self.posx = offsetX
                self.posy = self.screen.get_size()[1] - self.height + offsetY
                
            case "leftup":
                self.posx = offsetX
                self.posy = self.height + offsetY
                
            case "rightDown":
                self.posx = self.screen.get_size()[0] + offsetX - self.width
                self.posy = self.screen.get_size()[1] + offsetY - self.height
                
            case "rightUp":
                self.posx = self.screen.get_size()[0] + offsetX - self.width
                self.posy = self.height + offsetY
    
def HasClickedOnBtn(btn: Button, deactivate=True, changeClicked=False):
    mouse = pygame.mouse.get_pos()
    if btn.isClickable and btn.isActive and btn.posx <= mouse[0] <= (btn.posx + btn.width) and btn.posy <= mouse[1] <= (btn.posy + btn.height) and not btn.clicked:
        if(changeClicked):
            btn.clicked = True
        
        btn.isActive = (not deactivate)
        return True
    
    else:
        return False
    
#////////////////////////////////////////////////////////////////////////////////////////////////
        
class Text:
    def __init__(self, screen, text: str, posx=0, posy=0, font="Comic Sans MS", size=30, color=(0,0,0), isActive=True):
        self.screen = screen
        
        self.isActive = isActive
        
        self.text = text
        self.size = size
        self.fnt = font
        self.font = pygame.font.SysFont(font, self.size)
        self.color = color
        
        self.posx = posx
        self.posy = posy
        
    def Draw(self):
        self.font = pygame.font.SysFont(self.fnt, self.size)
        if(self.isActive):
            #inicializace knihovny
            if(not pygame.font.get_init()):
                pygame.font.init()
        
            #renderovani textu
            textToRender = self.font.render(self.text, True, self.color)
            self.screen.blit(textToRender, (self.posx, self.posy))
    
    def Align(self, position: str, offsetX=0, offsetY=0):
        match(position):
            case "center":
                self.posx = self.screen.get_size()[0]//2 + offsetX - self.font.size(self.text)[0]//2
                self.posy = self.screen.get_size()[1]//2 + offsetY - self.font.size(self.text)[1]//2
                
            case "leftDown":
                self.posx = offsetX
                self.posy = self.screen.get_size()[1] - self.font.size(self.text)[1] + offsetY
                
            case "leftup":
                self.posx = offsetX
                self.posy = self.font.size(self.text)[1] + offsetY
                
            case "rightDown":
                self.posx = self.screen.get_size()[0] + offsetX - self.font.size(self.text)[0]
                self.posy = self.screen.get_size()[1] + offsetY - self.font.size(self.text)[1]
                
            case "rightUp":
                self.posx = self.screen.get_size()[0] + offsetX - self.font.size(self.text)[0]
                self.posy = self.font.size(self.text)[1] + offsetY
        
        
#////////////////////////////////////////////////////////////////////////////////////////////////

class Music:
    def __init__(self, path: str, loop=True, channel=0, volume=1):
        self.path = path
        self.isPlaying = False
        self.loop = loop
        self.channel = channel
        self.volume = volume 
        self.sound = pygame.mixer.Sound(self.path)
        
    def play(self, volume=1):
        #inicializace knihovny
        if(not pygame.mixer.get_init()):
            pygame.mixer.init()
            
        if(volume != self.volume):
            self.volume = volume
            
        #pokud hudba nehraje zacne hrat
        if(not self.isPlaying):
            
            self.sound.set_volume(self.volume)
            if(self.loop):
                pygame.mixer.Channel(self.channel).play(self.sound, -1)
            else: 
                pygame.mixer.Channel(self.channel).play(self.sound)
            pygame.event.wait()
            self.isPlaying = True
        
    #
    def stop(self):
        #pokud hudba hraje prestane
        if(self.isPlaying):
            self.sound.set_volume(0.1)
            self.isPlaying = False

#////////////////////////////////////////////////////////////////////////////////////////////////

class Image:
    def __init__(self, screen, path: str, posx: int, posy: int, scale=1, isActive=True):
        self.screen = screen
        self.path = path
        
        self.isActive = isActive
        
        self.posx = posx
        self.posy = posy
        self.scale = scale
        
        #dostani obrazku
        self.img = pygame.image.load(self.path)
        self.img = pygame.transform.scale_by(self.img, self.scale) #zvetseni/zmenseni obrazku
        
    def Draw(self):
        if(self.isActive):
            #vykresleni
            self.screen.blit(self.img, (self.posx, self.posy))
            
    def Align(self, position: str, offsetX=0, offsetY=0):
        match(position):
            case "center":
                self.posx = self.screen.get_size()[0]//2 + offsetX - self.img.get_width()//2
                self.posy = self.screen.get_size()[1]//2 + offsetY - self.img.get_height()//2
                
            case "leftDown":
                self.posx = offsetX
                self.posy = self.screen.get_size()[1] - self.img.get_height() + offsetY
                
            case "leftup":
                self.posx = offsetX
                self.posy = self.img.get_height() + offsetY
                
            case "rightDown":
                self.posx = self.screen.get_size()[0] + offsetX - self.img.get_width()
                self.posy = self.screen.get_size()[1] + offsetY - self.img.get_height()
                
            case "rightUp":
                self.posx = self.screen.get_size()[0] + offsetX - self.img.get_width()
                self.posy = self.img.get_height() + offsetY
                
                
    def Move(self, changeX, changeY, move=True):
        if(move):
            self.posx += changeX/60
            self.posy += changeY/60
        
        
class Timer:
    def __init__(self, screen, width, height, maxTime=10, color=(0, 255, 0), pozadi=(100,100,100), posx=0, posy=0,):
        self.screen = screen
        self.color = color
        self.pozadi = pozadi
        self.posx = posx
        self.posy = posy
        self.width = width
        self.height = height
        self.maxTime = maxTime
        
        self.timeZero = 0
        self.started = False
        self.going = True
        self.failed = False
        self.passed = False
        
    def Draw(self, timeZero, time):
        if(not self.started):
            self.timeZero = timeZero
            self.started = True
        
        if(self.maxTime > ((time - self.timeZero)/60) and self.going):                                         
            rect2 = pygame.Rect(self.posx, self.posy, self.width, self.height)
            pygame.draw.rect(self.screen, self.pozadi, rect2)
            
            rect = pygame.Rect(self.posx, self.posy, self.width - (self.width * ((time - self.timeZero) / (60 *self.maxTime))), self.height)
            pygame.draw.rect(self.screen, self.color, rect)
            
            
        elif(self.going):
            self.failed = True
            
    def Align(self, position: str, offsetX=0, offsetY=0):
        match(position):
            case "center":
                self.posx = self.screen.get_size()[0]//2 + offsetX - self.width//2
                self.posy = self.screen.get_size()[1]//2 + offsetY - self.height//2
                
            case "leftDown":
                self.posx = offsetX
                self.posy = self.screen.get_size()[1] - self.height + offsetY
                
            case "leftup":
                self.posx = offsetX
                self.posy = self.height + offsetY
                
            case "rightDown":
                self.posx = self.screen.get_size()[0] + offsetX - self.width
                self.posy = self.screen.get_size()[1] + offsetY - self.height
                
            case "rightUp":
                self.posx = self.screen.get_size()[0] + offsetX - self.width
                self.posy = self.height + offsetY
                
    def ConditionMet(self):
        self.going = False
        self.passed = True
        
    def Reset(self):
        self.going = True
        self.timeZero = 0
        self.started = False
        
def getRandomNumWithSpace(min:int, max:int, start:int, stop:int):
    num = random.randrange(min, max ,1)
    while (num >= start and num <= stop):
        num = random.randrange(min, max ,1)
    return num