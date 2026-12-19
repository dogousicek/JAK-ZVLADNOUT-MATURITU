import pygame
from Assets import *
from Player import *
import math

pygame.init()
screenWidth = 1280
screenHeight = 720
screen = pygame.display.set_mode((screenWidth, screenHeight))
pygame.display.set_icon(pygame.image.load('images/konik.jpg'))
pygame.display.set_caption("Ultra-kruto-prisna hra")
clock = pygame.time.Clock()
running = True

# nesahat ^^^^^^^^^

#zvuk
FunnyMusic = Music('sound/RandomFunnyMusic.ogg')
FunnyMusic.play()

JapaneseBossMusic = Music('sound/JapaneseBossMusic.ogg')
SadMusic = Music('sound/SadMusic.ogg')
MysteryMusic = Music('sound/MysteryMusic.ogg')
PirateMetal = Music('sound/DrunkenSailor.ogg')
MedievalMusic = Music('sound/Medieval.ogg')
WizBackground = Music('sound/wizBackground.ogg')
VyhraMusic = Music('sound/StillAlive.ogg')
Halloween = Music('sound/Halloween.ogg')

FrenchMusic = Music('sound/FrenchMusic.ogg')
french1 = Music('sound/french1.ogg', False, 1)
french2 = Music('sound/french2.ogg', False, 1)
french25 = Music('sound/french2,5.ogg', False, 1)
french3 = Music('sound/french3.ogg', False, 1)
french4 = Music('sound/french4.ogg', False, 1)
french5 = Music('sound/french5.ogg', False, 1)
french6 = Music('sound/french6.ogg', False, 1)

player = Player(screen, 'images/player.png', 100)
player.Align("center", -200, -50)

#definice bossu/enemaku
svVaclav = Boss(screen, 100, 1.5, 'images/vasek.png', 0.6, 67)
svVaclav.Align("center", 200, -50)

vcela = Boss(screen, 50, 1.75, 'images/vcela.png', 0.6, 20)
vcela.Align("center", 200, -50)

banker = Boss(screen, 150, 1.25, 'images/banker.png', 0.6, 73)
banker.Align("center", 400, -50)

pirat = Boss(screen, 125, 2, 'images/pirat.png', 0.6, 40)
pirat.Align("center", 200, -50)

knight = Boss(screen, 200, 1.45, 'images/knightLeg0.png', 0.6, 69)
knight.Align("center", 200, -50)

slevovyKral = Boss(screen, 72, 0.8, 'images/kral.png', 0.6, 5)
slevovyKral.Align("center", 200, -50)

hugo = Boss(screen, 180, 1.8, 'images/hugo.png', 0.6, 90)
hugo.Align("center", 200, -50)

#obrazky
john = Image(screen, 'images/John.png', 700, 200, 0.5)
stenly = Image(screen, 'images/stenly.png', 850, 120, 0.4)
priest = Image(screen, 'images/Priest.png', 700, 120, 0.5)
zmrzlinovyStanek = Image(screen, 'images/zmrzlinashop.png', 800, 120, 0.6)
portal = Image(screen, 'images/portal.png', 800, 120, 0.6)
rat = Image(screen, 'images/rat.png', 700, 400, 1)
mikrovlnka = Image(screen, 'images/mikrovlnkaISIC.png', 800, 120, 1)

#definice tlacitek
startBtn = Button(screen, 0,0, 150, 150, "START", textSize=40)

continueBtn = Button(screen, 0, 0, 180, 80, "CONTINUE")
continueBtn.Align("center", offsetY=120)

zpetBtn = Button(screen, 0, 0, 300, 80, "Zpět")
zpetBtn.Align("center", 0, 120)

attackBtn = Button(screen, 0, 0, 300, 80, "Attack", color = (255, 0, 0), hoverColor = (200, 0, 0), textColor="white")
attackBtn.Align("center", -350, 285)
healBtn = Button(screen, 0, 0, 300, 80, "Heal", color = (0, 255, 0), hoverColor = (0, 200, 0))
healBtn.Align("center", 0, 285)
escapeBtn = Button(screen, 0, 0, 300, 80, 'Escape ' + "(" + str(player.luck) + "%)", color = (0, 0, 255), hoverColor = (0, 0, 200), textColor="white")

escapeBtn.Align("center", 350, 285)
auto = Timer(screen, 500, 80, 3)
auto.Align("center", 0, -300)
quick1 = Button(screen, random.randrange(100, 1180, 1), random.randrange(80, 500, 1), 50, 50, "STOP", textSize=15)
autoObrazek = Image(screen, 'images/auto.png', 0,0, 0.5)
autoObrazek.Align("center", 400)

prologAccept = Button(screen, 0, 0, 180, 80, "Accept")
prologAccept.Align("center", -200, 170)
prologReject = Button(screen, 0, 0, 180, 80, "Reject")
prologReject.Align("center", 200, 170)
prologPlus = False

metroNamRep = Button(screen, 0, 0, 300, 80, "Nám. Republiky")
metroNamRep.Align("center", -250, 200)
metroVaclav = Button(screen, 0, 0, 300, 80, "Václavské náměstí")
metroVaclav.Align("center", 250, 200)

vaclavakJindrisska = Button(screen, 0, 0, 300, 80, "Jindřišská ulice")
vaclavakJindrisska.Align("center", -350, 200)
vaclavakMuezum = Button(screen, 0, 0, 300, 80, "Národní muzeum")
vaclavakMuezum.Align("center", 0, 200)
vaclavakBoss = Button(screen, 0,0, 300, 80, "Svatý Vašek")
vaclavakBoss.Align("center", 350, 200)
vaclavakMetro = Button(screen, 0, 0, 300, 80, "Metro")
vaclavakMetro.Align("center", -350, 300)

jindriskaVaclavak = Button(screen, 0, 0, 300, 80, "Václavské náměstí")
jindriskaVaclavak.Align("center", -350, 300)
panskabtn = Button(screen, 0, 0, 300, 80, "Panská")
panskabtn.Align("center", 0, 300)
muzeumIluzi = Button(screen, 0, 0, 300, 80, "Muzeum iluzí")
muzeumIluzi.Align("center", 350, 300)

iluzeTimer = Timer(screen, 800, 80, 10)
iluzeA = Button(screen, 0, 0, 300, 80, "")
iluzeA.Align("center", -350, 300)
iluzeB = Button(screen, 0, 0, 300, 80, "")
iluzeB.Align("center", 0, 300)
iluzeC = Button(screen, 0, 0, 300, 80, "")
iluzeC.Align("center", 350, 300)
sarka = Image(screen, 'images/troll.png', 0, 0, 0.5)
sparkleA = Image(screen, 'images/sparkleB.png', 0, 0, 1)
sparkleB = Image(screen, 'images/sparkleV.png', 0, 0, 1)
sparkleC = Image(screen, 'images/sparkleY.png', 0, 0, 1)

frenchTimer = Timer(screen, 800, 80, 10)
frenchA = Button(screen, 0, 0, 300, 80, "")
frenchA.Align("center", -350, 200)
frenchB = Button(screen, 0, 0, 300, 80, "")
frenchB.Align("center", 0, 200)
frenchC = Button(screen, 0, 0, 300, 80, "")
frenchC.Align("center", 350, 200)
frenchman = Image(screen, 'images/french.png', 0, 0, 0.6)

panskaKrizovatka = Button(screen, 0, 0, 300, 80, "Křižovatka")
panskaKrizovatka.Align("center", -350, 200)
MaturitaBtn = Button(screen, 0, 0, 300, 80, "Maturita")
MaturitaBtn.Align("center", 0, 200)
panskajindriska = Button(screen, 0, 0, 300, 80, "Jindřišská ulice")
panskajindriska.Align("center", 350, 200)

krizovatkaLidl = Button(screen, 0, 0, 300, 80, "Lidl")
krizovatkaLidl.Align("center", -350, 200)
krizovatkaMyslbek = Button(screen, 0, 0, 300, 80, "Myslbek")
krizovatkaMyslbek.Align("center", 0, 200)
krizovatkaUlice = Button(screen, 0, 0, 300, 80, "Velká ulice")
krizovatkaUlice.Align("center", 350, 200)
krizovatkaPanska = Button(screen, 0, 0, 300, 80, "Panská")
krizovatkaPanska.Align("center", -350, 300)

uliceRight = Button(screen, 0, 0, 300, 80, "Pravá strana")
uliceRight.Align("center", 350, 200)
uliceLeft = Button(screen, 0, 0, 300, 80, "Levá strana")
uliceLeft.Align("center", 350, 200)

myslbekkrizovatka = Button(screen, 0, 0, 300, 80, "Křižovatka")
myslbekkrizovatka.Align("center", -200, 200)
myslbekUlicky = Button(screen, 0, 0, 300, 80, "Temné uličky")
myslbekUlicky.Align("center", 200, 200)

ulickystupartska = Button(screen, 0, 0, 300, 80, "Štupartská")
ulickystupartska.Align("center", -350, 200)
ulickyStaromak = Button(screen, 0, 0, 300, 80, "Staromák")
ulickyStaromak.Align("center", 0, 200)
ulickyRepublika = Button(screen, 0, 0, 300, 80, "Nám. Republiky")
ulickyRepublika.Align("center", -350, 300)
ulickyMyslebek = Button(screen, 0, 0, 300, 80, "Myslbek")
ulickyMyslebek.Align("center", 350, 200)
ulickyKostel = Button(screen, 0, 0, 300, 80, "Kostel")
ulickyKostel.Align("center", 0, 300)
ulickytemne = Button(screen, 0, 0, 300, 80, "Ztracené uličky")
ulickytemne.Align("center", 350, 300)

stupartskaUlicky = Button(screen, 0, 0, 300, 80, "Temné uličky")
stupartskaUlicky.Align("center", 350, 200)
stupartskaUcebna = Button(screen, 0, 0, 300, 80, "Učebna SH")
stupartskaUcebna.Align("center", -350, 200)

ucebnastupartska = Button(screen, 0, 0, 300, 80, "Ven")
ucebnastupartska.Align("center", 0, 250)

staromakOrloj = Button(screen, 0, 0, 300, 80, "Orloj")
staromakOrloj.Align("center", -350, 200)
staromakPariz = Button(screen, 0, 0, 300, 80, "Pařížská ulice")
staromakPariz.Align("center", 0, 200)
staromakFontana = Button(screen, 0, 0, 300, 80, "Fontána")
staromakFontana.Align("center", 350, 200)
staromakUlicky = Button(screen, 0, 0, 300, 80, "Temné uličky")
staromakUlicky.Align("center", -350, 300)

orlojTalk = Button(screen, 0, 0, 300, 80, "Donate")
orlojTalk.Align("center", -350, 200)
orlojAttack = Button(screen, 0, 0, 300, 80, "Attack")
orlojAttack.Align("center", 0, 200)
orlojPortal = Button(screen, 0, 0, 300, 80, "Portal")
orlojPortal.Align("center", -350, 300)
orlojStaromak = Button(screen, 0, 0, 300, 80, "Staroměstské náměstí")
orlojStaromak.Align("center", 350, 200)

portalstupartska = Button(screen, 0, 0, 300, 80, "Učebna SH")
portalstupartska.Align("leftDown")
portalPanska = Button(screen, 0, 0, 300, 80, "Panská")
portalPanska.Align("center", 0, 250)

wizard = Image(screen, 'images/wizard.png', 0, 0, 0.5)
s1 = Image(screen, 'images/s3.png', 0, 0, 1)
s2 = Image(screen, 'images/s2.png', 0, 0, 1)
s3 = Image(screen, 'images/s7.png', 0, 0, 1)
s4 = Image(screen, 'images/s6.png', 0, 0, 1)
s5 = Image(screen, 'images/s9.png', 0, 0, 1)

p1 = Image(screen, 'images/p1.png', 0, 0, 1)
p2 = Image(screen, 'images/p2.png', 0, 0, 1)
p3 = Image(screen, 'images/p3.png', 0, 0, 1)

republikaPalladium = Button(screen, 0, 0, 300, 80, "Palladium")
republikaPalladium.Align("center", -350, 200)
republikaJohn = Button(screen, 0, 0, 300, 80, "John Republika")
republikaJohn.Align("center", 0, 200)
republikaKotva = Button(screen, 0, 0, 300, 80, "Kotva")
republikaKotva.Align("center", 350, 200)
republikaMetro = Button(screen, 0, 0, 300, 80, "Metro")
republikaMetro.Align("center", -350, 300)
republikaulicky = Button(screen, 0, 0, 300, 80, "Temné uličky")
republikaulicky.Align("center", 0, 300)
republikazmrzlina = Button(screen, 0, 0, 300, 80, "Zmrzlina shop")
republikazmrzlina.Align("center", 350, 300)

zmrzlinakruhac = Button(screen, 0,0, 300, 80, "Kruháč")
zmrzlinakruhac.Align("center", 350, 200)
zmrzlinashop = Button(screen, 0, 0, 300, 80, "koupit zmrzlinu")
zmrzlinashop.Align("center", 0, 200)
zmzlinaRepublika = Button(screen, 0, 0, 300, 80, "Nám. Republiky")
zmzlinaRepublika.Align("center", -350, 200)

CNBtn = Button(screen, 0, 0, 300, 80, "Národní banka")
CNBtn.Align("center", -350, 200)
kruhacPrikop = Button(screen, 0, 0, 300, 80, "Na Příkopě")
kruhacPrikop.Align("center", 0, 200)
kruhacBrana = Button(screen, 0, 0, 300, 80, "Prašná brána")
kruhacBrana.Align("center", 350, 200)
kruhacZmrzlina = Button(screen, 0, 0, 300, 80, "Zmrzlina Shop")
kruhacZmrzlina.Align("center", -350, 300)

bankaTalk = Button(screen, 0, 0, 300, 80, "Talk")
bankaTalk.Align("center", 350, 300)
bankaFight = Button(screen, 0, 0, 300, 80, "Fight")
bankaFight.Align("center", 0, 300)
bankaKruhak = Button(screen, 0, 0, 300, 80, "Kruhak")
bankaKruhak.Align("center", -350, 300)
bankFight = False

prikopCasino = Button(screen, 0, 0, 300, 80, "Casino")
prikopCasino.Align("center", -350, 200)
prikopUlice = Button(screen, 0, 0, 300, 80, "Velká ulice")
prikopUlice.Align("center", 0, 200)
prikopLego = Button(screen, 0, 0, 300, 80, "Leg0 shop")
prikopLego.Align("center", 350, 200)
prikopZmrzlina = Button(screen, 0, 0, 300, 80, "Kruhák")
prikopZmrzlina.Align("center", -350, 300)

prasnaKlic = Button(screen, 800, 200, 75, 75, " ", color=(255, 255, 255), hoverColor=(255, 255, 255))
prasnaTimer = Timer(screen, 800, 50, 9)
prasnaTimer.Align("center", 0, -350)
pozadi = Image(screen, 'images/klice.png', 0, 0)
klic = Image(screen, 'images/klic.png', prasnaKlic.posx, prasnaKlic.posy, 0.4)

palladiumNakup = Button(screen, 0, 0, 300, 80, "Koupit kabát")
palladiumNakup.Align("center", -350, 200)
palladiumZpatky = Button(screen, 0, 0, 300, 80, "Nám. republiky")
palladiumZpatky.Align("center", 350, 200)

kostelZpatky = Button(screen, 0, 0, 300, 80, "Temné uličky")
kostelZpatky.Align("center", -350, 200)
kostelPomodlit = Button(screen, 0, 0, 300, 80, "Pomodlit se")
kostelPomodlit.Align("center", 0, 200)
kostelUtok = Button(screen, 0, 0, 300, 80, "Zaútočit")
kostelUtok.Align("center", 350, 200)
pomodlil = False
zautocilNaKneze = False

ruleta = Image(screen, 'images/ruleta.png', 0, 0, 0.8)
ruleta.Align("center", 0, 0)
ruletteBall = Image(screen, 'images/ruletaBall.png', ruleta.posx, ruleta.posy)
casinoVen = Button(screen, 0, 0, 300, 80, "Ven")
casinoVen.Align("leftDown")
casinoZelena = Button(screen, 0, 0, 300, 80, " ", color=(0, 255, 0), hoverColor=(0, 200, 0))
casinoZelena.Align("center", 350, 200)
casinoCervena= Button(screen, 0, 0, 300, 80, " ", color=(255, 0, 0), hoverColor=(200, 0, 0))
casinoCervena.Align("center", 0, 200)
casinoCerna = Button(screen, 0, 0, 300, 80, " ", color=(0, 0, 0), hoverColor=(0, 0, 0))
casinoCerna.Align("center", -350, 200)
casCislo = random.randrange(1, 99)
tocil = False
vyhral = False
zelena = False
if(casCislo < 50 ): #20 170
    ruletteBall.posx += 20
    ruletteBall.posy += 170
    outcome = "cerna"
elif(casCislo == 50):
    ruletteBall.posx += 155
    ruletteBall.posy += 50
    outcome = "zelena"
else:   #20 100
    ruletteBall.posx += 20
    ruletteBall.posy += 100
    outcome = "cervena"

velkaUcicePredMyslbek = Button(screen, 0, 0, 300, 80, "Křižovatka")
velkaUcicePredMyslbek.Align("center", 200, 200)
velkaUciceNaPrikopech = Button(screen, 0, 0, 300, 80, "Na příkopech")
velkaUciceNaPrikopech.Align("center", -200, 200)
velkaUciceLeva = Button(screen, 0, 0, 300, 80, "Doleva")
velkaUciceLeva.Align("center", -200, 300)
velkaUcicePrava = Button(screen, 0, 0, 300, 80, "Doprava")
velkaUcicePrava.Align("center", 200, 300)
dostalHpGentle = False
priselZNaPrikopech = False
gentleMan = Image(screen, 'images/gentleman.png', 0, 0, 0.5)
gentleMan.Align("center", 400, -50)
cernoBoss = Boss(screen, 64, 1.55, 'images/negros.png', 0.6, 50)
cernoBoss.Align("center", 400, -50)

maturita = Boss(screen, 500, 2.1, 'images/maturita.png', 0.5, 250)
maturita.Align("center", 200, -50)
podPul = False
podCtvrt = False
quickTimeMat = Button(screen, getRandomNumWithSpace(100, 1180, 420, 720), getRandomNumWithSpace(250, 700, 470, 600), 50, 50, "", textSize=15)
wrongTimeMat = Button(screen, getRandomNumWithSpace(100, 1180, 420, 720), getRandomNumWithSpace(250, 700, 470, 600), 50, 50, "", textSize=15)
Quick2x = getRandomNumWithSpace(100, 1180, 420, 720)
Wrong2x = getRandomNumWithSpace(100, 1180, 420, 720)
Quick3x = getRandomNumWithSpace(100, 1180, 420, 720)
Wrong3x = getRandomNumWithSpace(100, 1180, 420, 720)

Quick2y = getRandomNumWithSpace(250, 700, 470, 600)
Wrong2y = getRandomNumWithSpace(250, 700, 470, 600)
Quick3y = getRandomNumWithSpace(250, 700, 470, 600)
Wrong3y = getRandomNumWithSpace(250, 700, 470, 600)

TimerMat = Timer(screen, 500, 50, 5)
TimerMat.Align("center", 0, -350)
odpovedA = Button(screen, 0, 0, 300, 80, "")
odpovedA.Align("center", -350, 300)
odpovedB = Button(screen, 0, 0, 300, 80, "")
odpovedB.Align("center", 0, 300)
odpovedC = Button(screen, 0, 0, 300, 80, "")
odpovedC.Align("center", 350, 300)
otazka = 0
spravneOdpovedi = 0

gameOverBtn = Button(screen, 0, 0, 200, 100, "Zavřít hru", textSize=40)

Mapa = Image(screen, 'images/Mapa_Final_Final_Final_fr_thisTime.drawio.png', 0, 0, 1)
lastLevel = ""
hasMapOpen = False
pressingM = False

i = 0
iluze = 1
isic = False
french = 1

player.gameState = "title"

while running:
    
    if(player.health <= 0):
        player.gameState = "lost"

    #quit event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.font.quit()
            pygame.mixer.quit()
            pygame.quit()
        
    keyboardInput = pygame.key.get_pressed()
    if keyboardInput is not None:
        if keyboardInput[pygame.K_m]:
            
            if not pressingM:
                if not hasMapOpen:
                    lastLevel = player.gameState
                    player.ChangeLevel("mapa")
                else:
                    player.gameState = lastLevel
                hasMapOpen = not hasMapOpen

            pressingM = True
        else: 
            pressingM = False

            
    #pozadi        
    screen.fill("white")
    #vvvvvvvvv hra vvvvvvvvvvvvvvvvvvv

    if(player.healed < player.maxHeals):
        healBtn.isClickable = True
    else:
        healBtn.isClickable = False

    escapeBtn.text = 'Escape ' + "(" + str(player.luck) + "%)"
    match(player.gameState):
        case "mapa":
            Mapa.Draw()

        case "title":
            #tocici se kun
            polomer = 250
            konik = Image(screen, 'images/konik.jpg', 0, 0, 0.5)
            konik.Align("center", math.cos(i*.05) * polomer, math.sin(i*.05) * polomer)
            konik.Draw()
            
            #nazev
            title = Text(screen, "JAK ZVLADNOUT MATURITU", size=70)
            title.Align("center", offsetY = -250)
            title.color = ((i * .6)%255, (i * .8)%255, (i + 3)%255)
            title.Draw()
            #start btn
            startBtn.isActive = True
            startBtn.color = ((i * .10)%255, (i * .2)%255, i%255)
            startBtn.Align("center")
            startBtn.Draw()
            
            #input z buttonu
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(startBtn)):
                    player.ChangeLevel("prolog")
            
        case "prolog":
            #prolog text
            prologtext = Text(screen, 'Je večer před maturitou a vůbec ses na ní neučil a místo toho si hrál Minecraft,', size=30)
            prologtext.Align("center", offsetY=-325)
            prologtext.Draw()

            prologtext = Text(screen, 'Tak ses rozhodl že půjdeš do hospody U Nepojmenovatelného Čaroděje se opít.', size=30)
            prologtext.Align("center", offsetY=-290)
            prologtext.Draw()

            prologtext = Text(screen, '...', size=30)
            prologtext.Align("center", offsetY=-270)
            prologtext.Draw()

            prologtext = Text(screen, 'Po spustě drincích a stěžování ti barman nabídne tajnou fintu jak zvládnout maturitu', size=30)
            prologtext.Align("center", offsetY=-235)
            prologtext.Draw()

            if(prologPlus == True):
                prologtext = Text(screen, 'Po přijetí jeho nabídky ti přinese smažený sýr s hranolky a Magické (99%) pivo.', size=30)
                prologtext.Align("center", offsetY=-185)
                prologtext.Draw()

                prologtext = Text(screen, '...', size=30)
                prologtext.Align("center", offsetY=-165)
                prologtext.Draw()

                prologtext = Text(screen, 'Po snězení smažáku a vypití piva, jsi se úplně opilý rozhodl že už odejdeš, bohužel', size=30)
                prologtext.Align("center", offsetY=-130)
                prologtext.Draw()

                prologtext = Text(screen, 'jsi tak opilý že zakopneš a spadneš do metra kde se propadneš do temné strany Prahy.', size=30)
                prologtext.Align("center", offsetY=-95)
                prologtext.Draw()

                prologAccept.isActive = False
                prologReject.isActive = False
                continueBtn.isActive = True
                continueBtn.Draw()
            else:
                prologAccept.isActive = True
                prologReject.isActive = True
                prologAccept.Draw()
                prologReject.Draw()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(continueBtn)):
                    player.ChangeLevel("Metro")
                if(HasClickedOnBtn(prologReject)):
                    player.ChangeLevel("Konec")
                if(HasClickedOnBtn(prologAccept)):
                    prologPlus = True

        case "Metro":
            metroText = Text(screen, 'metro', 50, 50,size=50)
            metroText.Align("center", offsetY= -300)
            metroText.Draw()

            metro = Image(screen, 'images/metro.png', 0, 0, 1)
            metro.Align("center")
            metro.Draw()
                
            metroVaclav.isActive = True
            metroVaclav.Draw()
            metroNamRep.isActive = True
            metroNamRep.Draw()
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(metroVaclav)):
                    player.ChangeLevel("Vaclavak")
                        
                if(HasClickedOnBtn(metroNamRep)):
                    player.ChangeLevel("Republika")

        case "Vaclavak":
            #do levelu muze az po precteni
            if(player.cont):
                #tlacitka v levelu
                vaclavakBoss.isActive = True
                vaclavakMuezum.isActive = True
                vaclavakJindrisska.isActive = True
                vaclavakMetro.isActive = True

                #znemozneni pristupu znovu k bossovi
                if(svVaclav.isAlive == False):
                    vaclavakBoss.isClickable = False
                
                #vykresleni tlacitek
                vaclavakJindrisska.Draw()
                vaclavakMuezum.Draw()
                vaclavakBoss.Draw()
                vaclavakMetro.Draw()
                
                vaclavakText = Text(screen, "Václavské náměstí")
                vaclavakText.Align("center", -60, -300)
                vaclavakText.Draw()

                vaclavak = Image(screen, 'images/vaclavak.png', 0, 0, 1)
                vaclavak.Align("center")
                vaclavak.Draw()
                
                #input tlacitek
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(vaclavakBoss)):
                        player.ChangeLevel("VaclavakBoss")
                    if(HasClickedOnBtn(vaclavakMuezum)):
                        player.ChangeLevel("Muzeum")
                    if(HasClickedOnBtn(vaclavakJindrisska)):
                        player.ChangeLevel("Jindrisska")
                    if(HasClickedOnBtn(vaclavakMetro)):
                        player.ChangeLevel("Metro")
                        
            else:
                popisVaclavaku = Text(screen, 'Dorazil si na Václavák', size = 70)
                popisVaclavaku.Align("center", offsetY=-300)
                popisVaclavaku.Draw()

                popisVaclavaku2 = Text(screen,  'Jedno z hlavních náměstí v Praze.', size = 30)
                popisVaclavaku2.Align("center", offsetY = -220)
                popisVaclavaku2.Draw()

                popisVaclavaku3 = Text(screen, 'Jedná se o 750 m dlouhý a 60 m široký bulvár půdorysu protáhlého obdélníku,')
                popisVaclavaku3.Align("center", offsetY = -180)
                popisVaclavaku3.Draw()

                popisVaclavaku3 = Text(screen, 'který se svažuje od Národního muzea k metru.')
                popisVaclavaku3.Align("center", offsetY = -140)
                popisVaclavaku3.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
            
        case "VaclavakBoss":
            #zmena hudby
            FunnyMusic.stop()
            JapaneseBossMusic.play()
            #bossfight az po precteni
            if(player.cont):
                #pokud jeste neporazil tak bossfight
                if(svVaclav.isAlive):
                    svVaclav.Draw()
                    player.Draw()
                    
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                            svVaclav.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(svVaclav.DealDmg(random.randrange(5, 15, 1)))
                            
                        if(HasClickedOnBtn(healBtn, False, True)): #heal
                            player.Heal()
                            
                        if(HasClickedOnBtn(escapeBtn, False, True)):
                            if(random.randrange(1, 100, 1) < player.luck): #jen nejaka sance na utek
                                player.ChangeLevel("Vaclavak")
                                JapaneseBossMusic.stop()
                                FunnyMusic.play()
                                attackBtn.isActive = False
                                healBtn.isActive = False
                                escapeBtn.isActive = False
                            else:
                                player.TakeDamage(svVaclav.DealDmg(random.randrange(5, 15, 1)))
                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        attackBtn.clicked = False
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    vaclavVyhraText = Text(screen, 'Porazil jsi sv. Vaška!', size=70)
                    vaclavVyhraText.Align("center", 200, -100)
                    vaclavVyhraText.Draw()
                    
                    vaclavVyhraText2 = Text(screen, 'Dostáváš pero, které sis vyrobil z jeho kopí.', size=40)
                    vaclavVyhraText2.Align("center", 200, 0)
                    vaclavVyhraText2.Draw()
                    
                    vaclavVyhraText2 = Text(screen, '(+3 damage)')
                    vaclavVyhraText2.Align("center", 200, 50)
                    vaclavVyhraText2.Draw()
                    
                    player.dmgBuffs.update({"Pero z kopí sv. Vaška":(3, 'images/kopi.png', 60, 50, 0.5)})
                    player.Align("center", -400)
                    player.Draw()
                    
                    zpetBtn.isActive = True
                    zpetBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(zpetBtn)):
                            player.ChangeLevel("Vaclavak")
                            player.Align("center", -200, -50)
                            JapaneseBossMusic.stop()
                            FunnyMusic.play()
                
            else:
                popisSvVaclava = Text(screen, 'svatý Vašek', size = 70)
                popisSvVaclava.Align("center", offsetY=-300)
                popisSvVaclava.Draw()

                popis = Text(screen, 'Silný jako silnice.')
                popis.Align("center", offsetY= -220)
                popis.Draw()

                popis = Text(screen, 'Kleptomaiac a těžký alkoholik.')
                popis.Align("center", offsetY=-180)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "Muzeum":  #vojak, ktery a helmu z druhe sv,
            muzeumText = Text(screen, "Příjdeš do Národního muzea a zamíříš do nové výstavy 2. Světové války.\n"
                            +"Tam najdeš figurýnu vojáka, který bojoval pro Osu-Berlín-Řím-Tokio.\n"
                            +"Protože jsi ani nezaplatil za vstupa a chceš si vzít nějaký suvenýr,\n vezmeš si jeho stylovou helmu.\n (-5 příchozího damage)", 400, 200, size=25)
            muzeumText.Draw()
            
            player.armor.update({"stylová helma":(5, 'images/helma.png', -10, -95, 0.5)})
            player.Align("center", -400)
            player.Draw()
            
            zpetBtn.isActive = True
            zpetBtn.Draw()
            zpetBtn.Align("center", 0, 300)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(zpetBtn)):
                    player.ChangeLevel("Vaclavak")
                    player.Align("center", -200, -50)
                    vaclavakMuezum.isClickable = False
                    zpetBtn.Align("center", 0, 120)
        
        case "Jindrisska":
            if(player.cont or not auto.going):
                if(auto.going):
                    auto.Draw(i, i)
                    if(auto.failed):
                        player.health = -51
                        
                    player.Draw()
                    
                    autoObrazek.Move(-100, 0, auto.going)
                    autoObrazek.Draw()
                    
                    quick1.isActive = True
                    quick1.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(quick1, True, False)):
                            auto.ConditionMet()
                            quick1.isActive = False
                            
                else: 
                    player.Draw()
                    autoObrazek.Draw()
                    
                    prezilText = Text(screen, "Přežil jsi! Žádnou odměnu nedostaneš, být naživu ti musí stačit.")
                    prezilText.Align("center", 0, -300)
                    prezilText.Draw()
                    
                    jindriskaVaclavak.isActive = True
                    muzeumIluzi.isActive = True
                    panskabtn.isActive = True
                    
                    jindriskaVaclavak.Draw()
                    muzeumIluzi.Draw()
                    panskabtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(jindriskaVaclavak)):
                            player.ChangeLevel("Vaclavak")
                        if(HasClickedOnBtn(muzeumIluzi)):
                            player.ChangeLevel("MuzeumIluzi")
                        if(HasClickedOnBtn(panskabtn)):
                            player.ChangeLevel("Panska")
                
            else:
                popisJinrissky = Text(screen, "POZOR ŘÍTÍ SE NA TEBE AUTO!", size = 70)
                popisJinrissky.Align("center")
                popisJinrissky.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "MuzeumIluzi":
            FunnyMusic.stop()
            MysteryMusic.play()
            if(player.cont):
                
                player.Align("center", -400)
                player.Draw()
                
                sarka.Align("center", 200)
                sarka.Draw()
                
                polomerOtaceniHvezd = 150
                sparkleA.Align("center", 200 + math.cos(i*0.04) * polomerOtaceniHvezd, math.sin(i*.05)* polomerOtaceniHvezd)
                sparkleA.Draw()
                
                sparkleA.Align("center", 200 + math.cos(64+i*0.07) * polomerOtaceniHvezd, math.sin(i*.015)* polomerOtaceniHvezd)
                sparkleA.Draw()
                
                sparkleB.Align("center", 200 + math.cos(i*.064)* polomerOtaceniHvezd, math.sin(15+i*0.2)* polomerOtaceniHvezd)
                sparkleB.Draw()
                
                sparkleB.Align("center", 200 + math.cos(50+i*.01)* polomerOtaceniHvezd, math.sin(i*0.01)* polomerOtaceniHvezd)
                sparkleB.Draw()
                
                sparkleC.Align("center", 200 + math.cos(i*0.03)* polomerOtaceniHvezd, math.sin(i*0.09)* polomerOtaceniHvezd)
                sparkleC.Draw()
                
                sparkleC.Align("center", 200 + math.cos(i*0.05)* polomerOtaceniHvezd, math.sin(i*0.04)* polomerOtaceniHvezd)
                sparkleC.Draw()
                
                iluzeTimer.Align("center", 0, -300)
                
                match(iluze):
                    case 0:
                        spravne = Text(screen, "Zodpovědel jsi všechny mé skvělé hádanky správně.", size = 40)
                        spravne.Align("center", offsetY=-280)
                        spravne.Draw()
                        
                        cena = Text(screen, "Vem si moji hvězdičku za odměnu.", size = 30)
                        cena.Align("center", offsetY=-230)
                        cena.Draw()
                        
                        hvezdicka = Text(screen, "Papírová origami hvězdička (+5 při healování)")
                        hvezdicka.Align("center", offsetY=-180)
                        hvezdicka.Draw()
                        
                        player.healthBuffs.update({"Papírová origami hvězdička":(+5, 'images/sparkleY.png', -20, 0, 1)})
                        
                        zpetBtn.isActive = True
                        zpetBtn.Draw()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                player.ChangeLevel("Jindrisska")
                                player.Align("center", -200, -50)
                                muzeumIluzi.isClickable = False
                                zpetBtn.clicked = False
                                MysteryMusic.stop()
                                FunnyMusic.play()
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            zpetBtn.clicked = False
                    
                    case 1:
                        hadanka = Text(screen, "Letí vrána a v zobáku nese sýr. Ztratí ho. Co udělá?")
                        hadanka.Align("center", offsetY=-200)
                        hadanka.Draw()
                        
                        iluzeTimer.Draw(i, i)
                        iluzeA.text = "Spadne dolů"
                        iluzeA.isActive = True
                        iluzeB.text = "Poletí za ním"
                        iluzeB.isActive = True
                        iluzeC.text = "Smutná poletí dál"
                        iluzeC.isActive = True
                        
                        iluzeA.Draw()
                        iluzeB.Draw()
                        iluzeC.Draw()
                        
                        if(iluzeTimer.failed):
                            iluze = 20
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(iluzeA, True, True)):
                                iluze += 0.5
                                iluzeTimer.ConditionMet()
                                iluzeTimer.Reset()
                            if(HasClickedOnBtn(iluzeB, True, True)):
                                iluze = 20
                            if(HasClickedOnBtn(iluzeC, True, True)):
                                iluze = 20
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            iluzeA.clicked = False
                            iluzeB.clicked = False
                            iluzeC.clicked = False
                    
                    case 1.5:
                        hadanka = Text(screen, "Správně", size=50)
                        hadanka.Align("center", offsetY=-200)
                        hadanka.Draw()
                        
                        zpetBtn.isActive = True
                        zpetBtn.text = "Dal"
                        zpetBtn.Draw()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                iluze += 0.5
                                zpetBtn.text = "Zpět"
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            zpetBtn.clicked = False
                    
                    case 2:
                        if(iluzeTimer.failed):
                            iluze = 20
                        
                        hadanka = Text(screen, "V lese stojí dub, na něm roste padesát jablek. \nPřijde vichřice a sfoukne třicet jablek. \nKolik jablek na dubu zbude?")
                        hadanka.Align("center", 500, -235)
                        hadanka.Draw()
                        
                        iluzeTimer.Draw(i, i)
                        iluzeA.text = "Polovina"
                        iluzeA.isActive = True
                        iluzeB.text = "0"
                        iluzeB.isActive = True
                        iluzeC.text = "43"
                        iluzeC.isActive = True
                        
                        iluzeA.Draw()
                        iluzeB.Draw()
                        iluzeC.Draw()
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(iluzeA, False, True)):
                                iluze = 20
                            if(HasClickedOnBtn(iluzeB, False, True)):
                                iluze += 0.5
                                iluzeTimer.ConditionMet()
                                iluzeTimer.Reset()
                            if(HasClickedOnBtn(iluzeC, False, True)):
                                iluze = 20
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            iluzeA.clicked = False
                            iluzeB.clicked = False
                            iluzeC.clicked = False
                    
                    case 2.5:
                        hadanka = Text(screen, "Správně", size=50)
                        hadanka.Align("center", offsetY=-200)
                        hadanka.Draw()
                        
                        zpetBtn.isActive = True
                        zpetBtn.text = "Dal"
                        zpetBtn.Draw()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                iluze += 0.5
                                zpetBtn.text = "Zpět"
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            zpetBtn.clicked = False
                    
                    case 3: 
                        if(iluzeTimer.failed):
                            iluze = 20
                        hadanka = Text(screen, "Jak se směje 490 řeků v amfitheátru?", size = 50)
                        hadanka.Align("center", offsetY=-200)
                        hadanka.Draw()
                        
                        iluzeTimer.Draw(i, i)
                        iluzeA.text = "HAHAHA"
                        iluzeA.isActive = True
                        iluzeB.text = "XD"
                        iluzeB.isActive = True
                        iluzeC.text = "Nesmějí se"
                        iluzeC.isActive = True
                        
                        iluzeA.Draw()
                        iluzeB.Draw()
                        iluzeC.Draw()
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(iluzeA, False, True)):
                                iluze = 20
                            if(HasClickedOnBtn(iluzeB, False, True)):
                                iluze = 0
                                iluzeTimer.ConditionMet()
                                iluzeTimer.Reset()
                            if(HasClickedOnBtn(iluzeC, False, True)):
                                iluze = 20
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            iluzeA.clicked = False
                            iluzeB.clicked = False
                            iluzeC.clicked = False
                    
                    case 20:
                        hadanka = Text(screen, "ŠPATNĚ! ZMIZ MI Z OČÍ A UŽ SE NEVRACEJ!", size = 50)
                        hadanka.Align("center", offsetY=-200)
                        hadanka.Draw()
                        
                        zpetBtn.isActive = True
                        zpetBtn.Draw()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn)):
                                player.ChangeLevel("Jindrisska")
                                player.Align("center", -200, -50)
                                muzeumIluzi.isClickable = False
                                MysteryMusic.stop()
                                FunnyMusic.play()
                
            else:
                popisIluzi = Text(screen, "Vítej v Šárčině Muzeu Iluzí!", size = 60)
                popisIluzi.Align("center", offsetY=-200)
                popisIluzi.Draw()
                
                popisIluzi2 = Text(screen, "Zažiješ zde mnoho zábavy a možná si i něco odneseš.", size = 50)
                popisIluzi2.Align("center")
                popisIluzi2.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Panska": 
            if(player.cont):
                panskaKrizovatka.isActive = True
                panskajindriska.isActive = True
                MaturitaBtn.isActive = True

                panska = Image(screen, 'images/panska.png', 0, 0, 1)
                panska.Align("center", offsetY= 25)
                panska.Draw()
                
                if(not player.isic):
                    MaturitaBtn.isClickable = False
                else:
                    MaturitaBtn.isClickable = True

                panskaKrizovatka.Draw()
                panskajindriska.Draw()
                MaturitaBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(panskaKrizovatka)):
                        player.ChangeLevel("PredMyslbek")
                    if(HasClickedOnBtn(panskajindriska)):
                        player.ChangeLevel("Jindrisska")
                    if(HasClickedOnBtn(MaturitaBtn)):
                        player.ChangeLevel("Maturita")
            
            else:
                popisVaclavaku = Text(screen, 'Panská', size = 70)
                popisVaclavaku.Align("center", offsetY=-300)
                popisVaclavaku.Draw()

                popis = Text(screen, 'Panská tě změní.')
                popis.Align("center", offsetY=-220)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Republika":
            if(player.cont):
                republikaJohn.isActive = True
                republikaKotva.isActive = True
                republikaMetro.isActive = True
                republikaPalladium.isActive = True
                republikaulicky.isActive = True
                republikazmrzlina.isActive = True

                republika = Image(screen, 'images/republika.png', 0, 0, 1)
                republika.Align("center")
                republika.Draw()
                
                republikaJohn.Draw()
                republikaKotva.Draw()
                republikaMetro.Draw()
                republikaPalladium.Draw()
                republikaulicky.Draw()
                republikazmrzlina.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(republikaJohn)):
                        player.ChangeLevel("JohnRepublika")
                    if(HasClickedOnBtn(republikaKotva)):
                        player.ChangeLevel("Kotva")
                    if(HasClickedOnBtn(republikaMetro)):
                        player.ChangeLevel("Metro")
                    if(HasClickedOnBtn(republikaPalladium)):
                        player.ChangeLevel("Palladium")
                    if(HasClickedOnBtn(republikaulicky)):
                        player.ChangeLevel("Temneulicky")
                    if(HasClickedOnBtn(republikazmrzlina)):
                        player.ChangeLevel("RepublikaZmrzlina")
            else:
                popisVaclavaku = Text(screen, 'Dorazil si na Náměstí Republiky', size = 70)
                popisVaclavaku.Align("center", offsetY=-300)
                popisVaclavaku.Draw()

                popisRepublik = Text(screen, 'Vzniklo ve 14. století při hradbách na rozhraní Starého a Nového Města.')
                popisRepublik.Align("center", offsetY= -220)
                popisRepublik.Draw()

                popisRepublik = Text(screen, 'Od samého počátku se spíše než o náměstí jednalo o rušnou křižovatku.')
                popisRepublik.Align("center", offsetY= -180)
                popisRepublik.Draw()

                popisRepublik = Text(screen, 'Klíčovou roli mělo náměstí sehrát v plánech válečné nacistické přestavby Prahy.')
                popisRepublik.Align("center", offsetY= -140)
                popisRepublik.Draw()

                popisRepublik = Text(screen, 'Měla začínat monumentální reprezentativní třída, která by to spojila s prostorem pod Vítkovem,', size = 28)
                popisRepublik.Align("center", offsetY= -100)
                popisRepublik.Draw()

                popisRepublik = Text(screen, 'ale megalomanické plány nebyly realizovány.')
                popisRepublik.Align("center", offsetY = -60)
                popisRepublik.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "JohnRepublika":   
            #pridani 5000 aka zvyseni armoru o 10
            player.armor.update({"Petilitr":(0, 'images/petilitr.png', 0, 100, 0.5)})
            player.Draw()
            
            johnText = Text(screen, "Přišel jsi k pohlednému mládenci a on ti dal 5000 bankovku. \nCítíš se jako bys měl imunitu proti chudým lidem.")
            johnText.Align("center", 350, -300)
            johnText.Draw()
            
            john.Draw()
            
            zpetBtn.isActive = True
            zpetBtn.Align("center", 0, 300)
            zpetBtn.Draw()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(zpetBtn)):
                    player.ChangeLevel("Republika")
                    republikaJohn.isClickable = False
                    zpetBtn.Align("center", 0, 120)
                    player.petilitr = True

        case "Kotva":
            FunnyMusic.stop()
            JapaneseBossMusic.play()
            if(player.cont):
                if(vcela.isAlive):
                    vcela.Draw()
                    player.Draw()
                    
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):
                            vcela.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(vcela.DealDmg(random.randrange(5, 15, 1)))
                            
                        if(HasClickedOnBtn(healBtn, False, True)):
                            player.Heal()
                            
                        if(HasClickedOnBtn(escapeBtn, False, True)):
                            if(random.randrange(1, 100, 1) < player.luck):
                                player.ChangeLevel("Republika")
                                JapaneseBossMusic.stop()
                                FunnyMusic.play()
                            else:
                                player.TakeDamage(vcela.DealDmg(random.randrange(5, 15, 1)))
                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        attackBtn.clicked = False
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    
                    vaclavVyhraText = Text(screen, 'Porazil jsi Kotevní včelu!', size=65)
                    vaclavVyhraText.Align("center", 200, -100)
                    vaclavVyhraText.Draw()
                    
                    vaclavVyhraText2 = Text(screen, 'Rozhodla se, že ti chce pomáhat. Máš nového parťáka', size=30)
                    vaclavVyhraText2.Align("center", 200, 0)
                    vaclavVyhraText2.Draw()
                    
                    vaclavVyhraText2 = Text(screen, '(+8 damage)')
                    vaclavVyhraText2.Align("center", 200, 50)
                    vaclavVyhraText2.Draw()
                    
                    #pridani vcelky aka zvyseni dmg o 25
                    player.dmgBuffs.update({"Kotva":(8, 'images/vcela.png', -150, 0, 0.2)})
                    player.Align("center", -400)
                    player.Draw()
                    
                    zpetBtn.isActive = True
                    zpetBtn.Draw()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(zpetBtn)):
                            player.ChangeLevel("Republika")
                            player.Align("center", -200, -50)
                            JapaneseBossMusic.stop()
                            FunnyMusic.play()
                            republikaKotva.isClickable = False
                
            else:
                popisVcely = Text(screen, 'Kotevní včela', size = 70)
                popisVcely.Align("center", offsetY=-300)
                popisVcely.Draw()

                popis = Text(screen, 'Z obchodního centra si včely udělaly úl.')
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, 'A nemají rádi špatné loupežníky.')
                popis.Align("center", offsetY=-180)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Palladium":
            if(player.cont):
                player.Align("center", -400)
                player.Draw()
                stenly.Draw()
                
                palladiumNakup.isActive = True
                palladiumZpatky.isActive = True
                
                if(not player.petilitr):
                    palladiumNakup.isClickable = False
                else:
                    palladiumNakup.isClickable = True
                    
                palladiumNakup.Draw()
                palladiumZpatky.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(palladiumNakup)):
                        player.kabat = True
                        player.petilitr = False
                        player.armor.update({"kabat":(5, 'images/kabat.png', -25, 50, 0.3)})
                        player.healthBuffs.update({"palladium":(0, 'images/palladium.png', 10, 160, 0.5)})
                        player.armor.pop("Petilitr")
                        player.maxHealth += 15  #zvyseni max hp
                        palladiumNakup.isClickable = False
                    if(HasClickedOnBtn(palladiumZpatky)):
                        player.ChangeLevel("Republika")
                        player.Align("center", -200, -50)

                if(not player.kabat):
                    stenlyRec = Text(screen, "Můžu ti prodat pěkný kabát z medvědí kůže, ale jen pokud máš dost peněz.")
                    stenlyRec.Align("center", 0, -300)
                    stenlyRec.Draw()
                    
                else: 
                    stenlyRec = Text(screen, "Děkuju za peníze. Konečně si můžu koupit lístky na další koncert.")
                    stenlyRec.Align("center", 0, -300)
                    stenlyRec.Draw()
                    
                    stenlyRec = Text(screen, "Přihodil jsem ti tam i něco navíc.")
                    stenlyRec.Align("center", 0, -260)
                    stenlyRec.Draw()
                    
                    armr = Text(screen, "(+5 armor, +15 maxHP)")
                    armr.Align("center", 0, -200)
                    armr.Draw()
                    
                    player.palladium = True
                    armr = Text(screen, "+Palladium (hřejivé)")
                    armr.Align("center", 0, -150)
                    armr.Draw()
                    
                    republikaPalladium.isClickable = False
                    
                
                
            else:
                popisPalladko = Text(screen, 'Palladium (prodej kabátů)', size = 70)
                popisPalladko.Align("center", offsetY=-300)
                popisPalladko.Draw()

                popis = Text(screen, '(n-1)d prvek, 10. skupina, 5. perioda')
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, '1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d¹⁰ 4p⁶ 5s⁰ 4d¹⁰')
                popis.Align("center", offsetY=-180)
                popis.Draw()

                popis = Text(screen, 'Ušlechtilý, odolný, kujný a tažný kov, který je elektricky i tepelně středně dobře vodivý')
                popis.Align("center", offsetY=-140)
                popis.Draw()

                popis = Text(screen, 'Obsah v zemské kůře činí přibližně 0,0075–0,01 ppm (mg/kg).')
                popis.Align("center", offsetY=-100)
                popis.Draw()

                popis = Text(screen, 'velmi účinný katalyzátor')
                popis.Align("center", offsetY=-60)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Temneulicky":
            if(player.cont):
                screen.fill("black")
                ulickystupartska.isActive = True
                ulickyKostel.isActive = True
                ulickyMyslebek.isActive = True
                ulickyRepublika.isActive = True
                ulickyStaromak.isActive = True
                ulickytemne.isActive = True

                ulickystupartska.isClickable = player.stupka

                ulickyKostel.Draw()
                ulickyMyslebek.Draw()
                ulickyRepublika.Draw()
                ulickyStaromak.Draw()
                ulickystupartska.Draw()
                ulickytemne.Draw()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(ulickyKostel)):
                        player.ChangeLevel("Kostel")
                    if(HasClickedOnBtn(ulickyMyslebek)):
                        player.ChangeLevel("Myslbek")
                    if(HasClickedOnBtn(ulickyRepublika)):
                        player.ChangeLevel("Republika")
                    if(HasClickedOnBtn(ulickyStaromak)):
                        player.ChangeLevel("Staromak")
                    if(HasClickedOnBtn(ulickystupartska)):
                        player.ChangeLevel("stupartska")
                    if(HasClickedOnBtn(ulickytemne)):
                        player.ChangeLevel("Tenmnejsiulicky")
            else:
                screen.fill("black")
                popisUlicek = Text(screen, "Temné uličky", size = 70, color="white")
                popisUlicek.Align("center", offsetY=-300)
                popisUlicek.Draw()

                popis = Text(screen, 'Sem bys nikdy nešel sam, ale z nějakého důvodu jsi tu.', color="white")
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, 'Dále tu už být nechceš, vyber si kam půjdeš dál.', color="white")
                popis.Align("center", offsetY=-180)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Tenmnejsiulicky":
            player.healthBuffs.update({"Zlatak":(0, 'images/zlatak.png', 0, 100, 1)})
            player.Draw()

            ratText = Text(screen, "Potkal jsi Krysu a ukradl si jí zlaťáka \nCítíš se šťastnější")
            ratText.Align("center", 350, -300)
            ratText.Draw()

            rat.Draw()

            zpetBtn.isActive = True
            zpetBtn.Align("center", 0, 300)
            zpetBtn.Draw()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(zpetBtn)):
                    player.ChangeLevel("Temneulicky")
                    ulickytemne.isClickable = False
                    zpetBtn.Align("center", 0, 120)
                    player.zlatak = True

        case "Staromak":
            if player.cont:
                staromakOrloj.isActive = True
                staromakPariz.isActive = True
                staromakFontana.isActive = True
                staromakUlicky.isActive = True

                staromak = Image(screen, 'images/staromak.png', 0, 0, 1)
                staromak.Align("center")
                staromak.Draw()
                
                staromakFontana.isClickable = pirat.isAlive
                
                staromakOrloj.Draw()
                staromakPariz.Draw()
                staromakFontana.Draw()
                staromakUlicky.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(staromakOrloj)):
                        player.ChangeLevel("Orloj")
                    if(HasClickedOnBtn(staromakPariz)):
                        player.ChangeLevel("Pariz")
                    if(HasClickedOnBtn(staromakFontana)):
                        player.ChangeLevel("Fontana")
                    if(HasClickedOnBtn(staromakUlicky)):
                        player.ChangeLevel("Temneulicky")
            else:
                popisStaromak = Text(screen, "Staroměstské náměstí", size= 70)
                popisStaromak.Align("center", offsetY=-300)
                popisStaromak.Draw()

                popis = Text(screen, 'Nejkrásnější náměstí v Evropě.')
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, 'Nejstarší a nejvýznamnější náměstí historické Prahy.')
                popis.Align("center", offsetY=-180)
                popis.Draw()

                popis = Text(screen, 'V dlažbě náměstí je vyznačeno místo popravy 27 českých pánů (1621) a pražský poledník.')
                popis.Align("center", offsetY=-140)
                popis.Draw()

                popis = Text(screen, 'Nikomu to neříkej, ale pod náměstím je továrna na vládní ptačí drony, aby tě mohly špehovat.', size = 29)
                popis.Align("center", offsetY=-100)
                popis.Draw()
                            
                continueBtn.isActive = True
                continueBtn.Draw()
                            
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Pariz":
            FunnyMusic.stop()
            FrenchMusic.play(0.25)
            if(player.cont):
                
                player.Align("center", -400)
                player.Draw()

                frenchman.Align("center", 200)
                frenchman.Draw()

                frenchTimer.Align("center", 0, -300)

                match(french):
                    case 0:
                        french6.play()
                        odpoved = Text(screen, "(ŠPATNĚ!!! TĚĎ TĚ ZMLÁTÍM SVOU BAGETOU A VYKOPNU!!)", size = 40)
                        odpoved.Align("center", offsetY=-200)
                        odpoved.Draw()
                        
                        zpetBtn.isActive = True
                        zpetBtn.Draw()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn)):
                                player.ChangeLevel("Staromak")
                                player.Align("center", -200, -50)
                                staromakPariz.isClickable = False
                                FrenchMusic.stop()
                                FunnyMusic.play()
                    
                    case 1:
                        french2.play()
                        otazka = Text(screen, "(Jak se řekne ano v mém nádherném jazyce?)")
                        otazka.Align("center", offsetY = -200)
                        otazka.Draw()
                        
                        frenchTimer.Draw(i, i)
                        
                        frenchA.isActive = True
                        frenchA.text = "Oui"
                        frenchA.Draw()
                        frenchB.text = "We"
                        frenchB.isActive = True
                        frenchB.Draw()
                        frenchC.text = "Kví"
                        frenchC.isActive = True
                        frenchC.Draw()

                        if(frenchTimer.failed):
                            french = 0
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(frenchA, True, True)):
                                french += 4
                                frenchTimer.ConditionMet()
                                frenchTimer.Reset()
                            if(HasClickedOnBtn(frenchB, True, True)):
                                french = 0
                            if(HasClickedOnBtn(frenchC, True, True)):
                                french = 0

                        if event.type == pygame.MOUSEBUTTONUP:
                            frenchA.clicked = False
                            frenchB.clicked = False
                            frenchC.clicked = False
                    
                    case 5:
                        french25.play()
                        odpoved = Text(screen, "Oui (to je správná odpověď)", size = 50)
                        odpoved.Align("center", offsetY = -300)
                        odpoved.Draw()

                        zpetBtn.isActive = True
                        zpetBtn.text = "Dál"
                        zpetBtn.Draw()
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn)):
                                french += 5
                                zpetBtn.text = "Zpět"
                        
                        if event.type == pygame.MOUSEBUTTONUP:
                            zpetBtn.clicked = False
                            
                    case 10:
                        french3.play()
                        french25.stop()
                        if(frenchTimer.failed):
                            iluze = 20
                        
                        otazka = Text(screen, "(Co udělá francouz, když se podíváme do zrcadla.)")
                        otazka.Align("center", offsetY = -200)
                        otazka.Draw()

                        frenchTimer.Draw(i, i)
                        frenchA.text = "Dá mu polibek"
                        frenchA.isActive = True
                        frenchB.text = "Lekne se"
                        frenchB.isActive = True
                        frenchC.text = "Vzdá se"
                        frenchC.isActive = True

                        frenchA.Draw()
                        frenchB.Draw()
                        frenchC.Draw()

                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(frenchA, False, True)):
                                french = 0
                            if(HasClickedOnBtn(frenchB, False, True)):
                                french = 0
                            if(HasClickedOnBtn(frenchC, False, True)):
                                french += 5
                                frenchTimer.ConditionMet()
                                frenchTimer.Reset()
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            frenchA.clicked = False
                            frenchB.clicked = False
                            frenchC.clicked = False

                    case 15:
                        french25.play()
                        odpoved = Text(screen, "Qui (to je správná odpověď)", size = 50)
                        odpoved.Align("center", offsetY = -300)
                        odpoved.Draw()

                        zpetBtn.isActive = True
                        zpetBtn.text = "Dál"
                        zpetBtn.Draw()
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn)):
                                french += 5
                                zpetBtn.text = "Zpět"
                        
                        if event.type == pygame.MOUSEBUTTONUP:
                            zpetBtn.clicked = False

                    case 20:
                        french4.play()
                        french25.stop()
                        if(frenchTimer.failed):
                            iluze = 20
                        
                        otazka = Text(screen, "(Co je v překladu le poison)")
                        otazka.Align("center", offsetY = -200)
                        otazka.Draw()

                        frenchTimer.Draw(i, i)
                        frenchA.text = "Ryba"
                        frenchA.isActive = True
                        frenchB.text = "Jed"
                        frenchB.isActive = True
                        frenchC.text = "Pomník"
                        frenchC.isActive = True

                        frenchA.Draw()
                        frenchB.Draw()
                        frenchC.Draw()

                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(frenchA, False, True)):
                                french = 100
                                frenchTimer.ConditionMet()
                                frenchTimer.Reset()
                            if(HasClickedOnBtn(frenchB, False, True)):
                                french = 0
                            if(HasClickedOnBtn(frenchC, False, True)):
                                french = 0
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            frenchA.clicked = False
                            frenchB.clicked = False
                            frenchC.clicked = False
                            
                    case 100:
                        french5.play()
                        odpoved = Text(screen, "(Neuvěřitelné, ty jsi správně odpověděl na všechny moje otázky!?)", size = 35)
                        odpoved.Align("center", offsetY = -300)
                        odpoved.Draw()

                        odpovedi = Text(screen, "(Jako odměnu tě nechám si kousnout mé bagety) (+10 max hp)", size = 35)
                        odpovedi.Align("center", offsetY = -250)
                        odpovedi.Draw()

                        zpetBtn.isActive = True
                        zpetBtn.Draw()
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                player.ChangeLevel("Staromak")
                                player.Align("center", -200, -50)
                                staromakPariz.isClickable = False
                                zpetBtn.clicked = False
                                player.maxHealth += 10
                                FrenchMusic.stop()
                                FunnyMusic.play()
                                otazka = 0
                                french = 0
                                
                        if event.type == pygame.MOUSEBUTTONUP:
                            zpetBtn.clicked = False

                    

            else:
                french1.play()
                popisPariz = Text(screen, "(Oi ty, zašel jsi do špatné ulice!)", size = 40)
                popisPariz.Align("center", offsetY=-300)
                popisPariz.Draw()

                popisParizB = Text(screen, "(Teď musíš správně odpovědět na tři otázky jinak tě zmlátím mojí bagetou)", size = 30)
                popisParizB.Align("center", offsetY = -250)
                popisParizB.Draw()

                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Fontana":
            FunnyMusic.stop()
            PirateMetal.play()
            if(player.cont):
                if(pirat.isAlive):
                    pirat.Draw()
                    player.Draw()
                    
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):
                            pirat.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(pirat.DealDmg(random.randrange(5, 15, 1)))
                            
                        if(HasClickedOnBtn(healBtn, False, True)):
                            player.Heal()
                            
                        if(HasClickedOnBtn(escapeBtn, False, True)):
                            if(random.randrange(1, 100, 1) < player.luck):
                                player.ChangeLevel("Staromak")
                                PirateMetal.stop()
                                FunnyMusic.play()
                                attackBtn.isActive = False
                                healBtn.isActive = False
                                escapeBtn.isActive = False
                            else:
                                player.TakeDamage(pirat.DealDmg(random.randrange(5, 15, 1)))
                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        attackBtn.clicked = False
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    piratVyhraText = Text(screen, 'Porazil jsi Piráta', size=70)
                    piratVyhraText.Align("center", 200, -100)
                    piratVyhraText.Draw()
                    
                    piratVyhraText2 = Text(screen, 'Bereš si náplň do pera', size=40)
                    piratVyhraText2.Align("center", 200, 0)
                    piratVyhraText2.Draw()
                    
                    piratVyhraText2 = Text(screen, '(+7 damage)')
                    piratVyhraText2.Align("center", 200, 50)
                    piratVyhraText2.Draw()
                    
                    player.dmgBuffs.update({"Inkoust":(7, 'images/napln.png', 60, 50, 0.5)})
                    player.Align("center", -400)
                    player.Draw()
                    
                    zpetBtn.isActive = True
                    zpetBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(zpetBtn)):
                            player.ChangeLevel("Staromak")
                            player.Align("center", -200, -50)
                            PirateMetal.stop()
                            FunnyMusic.play()
                
            else:
                popisFontany = Text(screen, "Fontána", size = 70)
                popisFontany.Align("center", offsetY=-300)
                popisFontany.Draw()

                popis = Text(screen, 'Tato nádherná fontána má vodu z řeky Rýn i s tím bordelem co tam byl.')
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, 'Křest této fontány udělal Kapitán Jack Sparrow.')
                popis.Align("center", offsetY=-180)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Orloj":
            FunnyMusic.stop()
            WizBackground.play()
            if(player.cont):
                player.Align("center", -300, -50)
                player.Draw()

                wizard.Align("center", 100 , -370)
                wizard.Draw()
                
                polomerOtocS = 50
                s1.Align("center", 200 + math.cos(i*0.04) * polomerOtocS, math.sin(i*.05)* polomerOtocS)
                s1.Draw()

                s1.Align("center", 200 + math.cos(25+i*0.084) * polomerOtocS, math.sin(i*.015)* polomerOtocS)
                s1.Draw()

                s2.Align("center", 200 + math.cos(4+i*0.034) * polomerOtocS, math.sin(i*.048)* polomerOtocS)
                s2.Draw()
                
                s2.Align("center", 200 + math.cos(i*0.09) * polomerOtocS, math.sin(i*.09)* polomerOtocS)
                s2.Draw()

                s3.Align("center", 200 + math.cos(i*0.44) * polomerOtocS, math.sin(42+i*.07)* polomerOtocS)
                s3.Draw()

                s3.Align("center", 200 + math.cos(i*0.047) * polomerOtocS, math.sin(34+i*.05)* polomerOtocS)
                s3.Draw()

                s4.Align("center", 200 + math.cos(i*0.02) * polomerOtocS, math.sin(i*.5)* polomerOtocS)
                s4.Draw()

                s4.Align("center", 200 + math.cos(i*0.067) * polomerOtocS, math.sin(i*.085)* polomerOtocS)
                s4.Draw()

                s5.Align("center", 200 + math.cos(i*0.015) * polomerOtocS, math.sin(i*.031)* polomerOtocS)
                s5.Draw()

                s5.Align("center", 200 + math.cos(53+i*0.04) * polomerOtocS, math.sin(i*.04)* polomerOtocS)
                s5.Draw()

                orlojTalk.isActive = True
                orlojAttack.isActive = True
                orlojStaromak.isActive = True

                orlojTalk.isClickable = player.stoMil

                orlojPortal.isActive = player.portal
                
                if player.sigil and player.stoMil:
                    player.dmgBuffs.pop('stoMil')
                    player.stoMil = False
                    player.dmgBuffs.update({"sigil":(5, 'images/s7.png', 0, 0, 0.5)})
                    player.portal = True
                    
                elif player.sigil:
                    donateText = Text(screen, "d̷͍͇̞̤͎́́̓̈́̈́͘͝ě̷̡̬͕̹͚̰̭̥̱̍͆̇̅̿́k̷̲̖̥͉̠̊̃̽ų̵̯̟̲͍̀̔͋͌͝j̷̗̘̫̣̞̘̐́͜i̷̬̭̼͆̈́͂̊͠͝͝͝ͅ ̷͓̻͍̮̺̤͇̈́͗͐̈́̐͜m̴̫͙̲̾̈́̈́͒̆ó̶̢͍̦͈̙̼̭͊̊͆̃̈͋c̴̖͇̉̀͂͗́̐̽,̵̩̽̑͋͛̑̈̅̈͝ ̵͍̺̳̞̰͛͐j̷̨͎̙̦͚͇̤̓͗̈́̉̅ä̵̡͕́k̶̨̡̰͎̥̥͈͌̑̃̓͝ò̴̭̲̻͕̓͌̅̓͂̎͘ ̶̹̼͈̖͇̘͋p̸̬͎̦̓̅̃̋͝ͅò̶̧̗̾̉ḍ̵̌͋́̋͒͝͝ě̴̗̮̹͚̰̖̯̜̭̎͒̉͐̀k̸̢̪̟̳͓̀̽̍̌͋͠o̸̧̨̖̹̥̳͎͊̎̏͗̉͗͆͘͜v̵̝̹͔̥̻̑̇͑̒̒͌̅̈̋á̴̢͔̯͙͒͌̉̉͂̔̚n̵̨͖͍̤͙͒̑͋̏́͠į̵̘̠͎̖̦́͛̂̇̈́̃͊ ̸̼̼̄̀̈́ẗ̶͕͖̭̼͔i̶͎͓͐̑͘͠͠ ̸̣͓̳̺͇̖̱͍̥͑̂͛̅̕d̸̮̫͍͍̟̈̑̆̇͌̑̊͗á̷̙̞̰͆m̴̜̝͎͓̰͋ ̵̟͇̻̺̤̠̅̿͗̕t̸͕͈͓̥̥̟̖̑́͑ű̷͕̳̉h̷͎̣̬̲̹̦̳͒̓̊̔̕͜l̴̢̥̮͎͙̱̙͋͌̀̾̇̐̕͝͝ě̸͕̈́̓̓̀̆̓͝ ̸̡̬̪͉͚͈̾̈́ŕ̶͇̤̯̔̕̕u̷̢̼̘̯͕̍̓͐ͅṉ̵̱͇̉͜ù̸̫̠̹͉̱͈̻͋͊̊͑,̵͙̦̥̤̺̙̩̤̿̆̾̋̋̈́͆͊͆ ̴̢̻̭͍͓̯̩̈́̈͊́ả̶̡̩͍͚̟͔͖͑̓͆̕̕͝͝ ̶̳̝͙̣͑̍̏͐̚͘ͅn̴̢̡̲̞̼͙̉̂̌ẽ̸̯͇̉̊͋̀̂̃͋̆͜c̶̲̍̏͑̌̏͊ȟ̸̝͎̯̰͋̄͑͜á̶͓͓̫͕̺͇̙̹̏̔̂̑͆̀͆̈́̕ḿ̴͍̝̦̜͙̤͈̄̅͗͋ ̸̧̛̱̫̤̄̇̾̾̽̚͘t̵̼͆ě̶̫̞̼̺͌͂̂̿̂̊͜ ̷̢̖͙͓̜̠͊̆̄̋͌̾̊̓p̴̯̪͕͈̟̈́ó̴̢̡̭̗̬̖͕ȕ̴̡̲͕̣͊̐͋͒̐̕͝ž̴̲̭̳̣̎̾̏̏͊í̴̡͕͔̙͎̠̳͈̜̒̌͗̎̾̋͊͋ṫ̶͎͒͜ ̶̨̣̲̼̮̭̫̟̀͆͛̇m̷̦̘͖͚̮͆̋̀̌͗̕ů̶͕̊j̴̭̞͍̬̈́ ̴̧̃̋̇́̋̑̚p̵̲̪͊͒̑ö̷̫͓͉͕́̀̒̀̿̚͝r̸͎̺̬̈́̃̉͑̄̈́̂͘t̶̡̛̛̫̗͙̱̹͓̐͐̍͌̈́̚͜͝á̸̛͇̘̟͍̗͕̤̈́̓̆̑͒̕l̴͙̑̍͆͋̈́", size = 40, font = "Times New Roman")
                    donateText.Align("center", offsetY = -300)
                    donateText.Draw()

                    donateText2 = Text(screen, "dostal jsi Runu (+5 DMG)", size = 30)
                    donateText2.Align("center", -100,-200)
                    donateText2.Draw()

                else:
                    talk = Text(screen, "Ẓ̴̲̞̜̫̖̜͍͍͠ͅd̴͓͕̫̮̞̰̖̩̾̽̆͂́̈́͛̈̊̏͜r̶̳͛̑̅a̸͔̠̺̥̩̼̩͎̪͖͂̈̋̅̉͑̊̃͋͘͘͘̕͝v̸̡̥̪̤̲͇̦̰̱͔͖̦̳̫̒̿̅͐̓͗̀͗͊̉̆̾̔̀̕í̵̧͍͉̖͔̪̞̗͔̻͕͉̭̄̈́̆̊͌m̷̧̤̫͐ ̵̡̢̨̡̛̛̙̖̖̞͇̩̱̻̰́͆̽̔̅̐̓̈̋ș̷̢̱̰̼͕͎͙͓͇̬͈̑͒̉͗͂̏̈́̈́͒̄̑͛̅̋̚͠t̵̯̖̯̆̃̓̈̿͊͒́̓ư̶̧̫̘̜̟͕̓̾͐̂̂͊̂̿̆̽̈̽̿͠d̶̢̨̛̲̰̰̖̼͖̉̂͌͛̀̈́̑͒́͂̈́͊̎̍͜͜͝ͅe̸̝͉͎͆͋̈́̓̑́͝ṇ̷̮̫̻̠̟̗̖͗̀̐̈́̇̽̾̑̅̂̆͝ţ̸̢̖̻͕͔͎̬͙͔̫̽́̉̋͑͊̔̂͆͛̽̀̃͘͜͝ͅͅe̷̡̖̭̹̗̻̘̹̯͈̳̙̠̿̽͆̊̌̄͑̈́́͆̂͛̀̎̀̕͜,̶̖̬̦̙̥͂̑̂ ̴̨̗̻̻̰̮̗̫̬̞̃̈́̄̂͒̽̿͌̀̎͂̈́́̓̚̚͜͝p̶̡̘̪̻̗͔̮̪͍̯̮͖͋̂̓̅̈́̕r̴̢̹̦̘͈̜̲̝͈͋̏͒̊̾͗̏̾͒͒̍͘ȭ̴̩̰̺͕̈̆̅̉̆̈́̀̕͜͠ç̸̝̬̌̂͋͛͋̇̎̇̉̑̑̉̐̍͛̏̕ ̵̢̢͕̠̖̯͍̞͔͔͓̘͖͓̅͒́̐̈ś̵̨͕͍̱͍͗̒̒̂̊̐̓̉̅̑͌̓̑͒͘̕i̵͎̮̟̗͈͛̏͑͛̀̍̚̚͘͠ ̵̢̨̨̤̱̜͎̰̫̜̝̼̦̌́͌̾͗̈͋͜͝ͅz̸̧̬̫̪͎̙̹͇̗̱͇̥͓͙͊̈͒͒̾̈́͗̆̉̍̒̑̕͘̕͜ă̷̝̳̟̆͐̈̍̿̓̾̍̏͐͛͛͐̈́͛̚ ̷̢̧̛͚̝̝̥̹̀̆̓̌̀̈́̀͋̏̈́̾͋̀̂̽͝m̵̨̧̤̖̫̪͚̜͖̦̥̞͒̅̈́̓̐̂͛̀̀̉̋̚͜͜n̴̤͖̯̘͍͓̳̙̭̒͌̃̍̒̄̑̊̋̔̀̕̕͜͠ơ̴̧̛̏́̓͆̍̆̇̋̆u̶̱͚͙̥͔͉̝̱̝̬͂̿̑͜ ̴̧̙̩̹̞̥̥͂̑̄̾̀̑͌̂̔̍͊̄͘͘͝p̸̙̙̰̘̟͚͔̦̓̈́̐͂́̚͝ř̵̞̭̖̻̣͙̌̇̓́̈́̊i̶̬̝̹͎̟͈̺̬̮͖͚̤̮̦͖͚̪͒̍̅̀̊̈́̎̏̕͘̚͠š̸̡̨̺̟͉̈́͛̀͗̊̄͊̀͌͜e̸͓̯̼͇̒̾́̽͜l̷͈̱̩͉̪̲͎͂͝?̶̡̡̥͖̪̱̪̺̖̥͔̮͕̈̓̑̑̾̅̈͝͝", size = 40, font = "Times New Roman")
                    talk.Align("center", offsetY = -300)
                    talk.Draw()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(orlojTalk)):
                        player.sigil = True
                    if(HasClickedOnBtn(orlojAttack)):
                        player.ChangeLevel("WizLost")
                    if(HasClickedOnBtn(orlojStaromak)):
                        player.ChangeLevel("Staromak")
                        WizBackground.stop()
                        FunnyMusic.play()
                    if(HasClickedOnBtn(orlojPortal)):
                        player.ChangeLevel("Portal")

                orlojTalk.Draw()
                orlojAttack.Draw()
                orlojStaromak.Draw()
                orlojPortal.Draw()

            else:
                popisOrloj = Text(screen, "Orloj", size = 70)
                popisOrloj.Align("center", offsetY=-300)
                popisOrloj.Draw()

                popis = Text(screen, 'Z astronomických hodin si Nepojmenovatelný Čaroděj udělal magickou věž')
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, 'Rada od Game Creatora', color="red")
                popis.Align("center", offsetY=-180)
                popis.Draw()

                popis = Text(screen, 'Nesnaž se bojovat s čarodějem který vytvořil tuto stranu Prahy')
                popis.Align("center", offsetY=-140)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "Portal":
            if (player.cont):
                portal.Align("center")
                portal.Draw()

                polomerOtocP = 200
                p1.Align("center", math.cos(i*0.04) * polomerOtocP, math.sin(i*.05)* polomerOtocP)
                p1.Draw()

                p1.Align("center", math.cos(4+i*0.034) * polomerOtocP, math.sin(i*.048)* polomerOtocP)
                p1.Draw()
                
                p1.Align("center", math.cos(i*0.09) * polomerOtocP, math.sin(i*.09)* polomerOtocP)
                p1.Draw()

                p2.Align("center", math.cos(i*0.44) * polomerOtocP, math.sin(42+i*.07)* polomerOtocP)
                p2.Draw()

                p2.Align("center", math.cos(i*0.047) * polomerOtocP, math.sin(34+i*.05)* polomerOtocP)
                p2.Draw()

                p2.Align("center", math.cos(i*0.02) * polomerOtocP, math.sin(i*.5)* polomerOtocP)
                p2.Draw()

                p3.Align("center", math.cos(i*0.067) * polomerOtocP, math.sin(i*.085)* polomerOtocP)
                p3.Draw()

                p3.Align("center", math.cos(i*0.015) * polomerOtocP, math.sin(i*.031)* polomerOtocP)
                p3.Draw()

                p3.Align("center", math.cos(53+i*0.04) * polomerOtocP, math.sin(i*.04)* polomerOtocP)
                p3.Draw()

                portalstupartska.isActive = True

                if (player.isic == True):
                    portalstupartska.isActive = False
                    portalPanska.isActive = True
                    portalPanska.Draw()

                portalstupartska.Draw()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(portalstupartska)):
                        player.ChangeLevel("UcebnaSH")
                        WizBackground.stop()
                        FunnyMusic.play()
                    if(HasClickedOnBtn(portalPanska)):
                        player.ChangeLevel("Panska")
                        WizBackground.stop()
                        FunnyMusic.play()
            else:
                popisCNB = Text(screen, "Portal", size = 70)
                popisCNB.Align("center", offsetY=-300)
                popisCNB.Draw()

                popis = Text(screen, 'Gabe si zaslouží novou jachtu.')
                popis.Align("center", offsetY=-220)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "WizLost":
            SadMusic.play()
            prohralText = Text(screen, "...", size=40)
            prohralText.Align("center", 0, -150)
            prohralText.Draw()

            prohralText.text = "To byl hodně špatný nápad"
            prohralText.Align("center", 0, -100)
            prohralText.Draw()
            
            prohralText.text = "Přemocný čaroděj tě one-shotnul a ty jsi zemřel"
            prohralText.Align("center", 0, -50)
            prohralText.Draw()
            
            gameOverBtn.isActive = True
            gameOverBtn.Align("center", offsetY=250)
            gameOverBtn.Draw()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(gameOverBtn, changeClicked = True)):
                    pass
                            
            if event.type == pygame.MOUSEBUTTONUP:
                if(gameOverBtn.clicked):
                    pygame.quit()
                    pygame.QUIT
                    gameOverBtn.clicked = False

        case "stupartska":
            if player.cont:
                stupkaText = Text(screen, "jsi ve Štuparstký, ale bohužel jsou zavřené dveře", size = 50)
                stupkaText.Align("center", 0, -300)
                stupkaText.Draw()

                stupka = Image(screen, 'images/stupka.png', 0, 0, 1)
                stupka.Align("center")
                stupka.Draw()

                stupartskaUlicky.isActive = True
                stupartskaUcebna.isActive = True

                stupartskaUcebna.isClickable = player.magickyPrach

                stupartskaUlicky.Draw()
                stupartskaUcebna.Draw()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(stupartskaUlicky)):
                        player.ChangeLevel("Temneulicky")
                    if(HasClickedOnBtn(stupartskaUcebna)):
                        player.ChangeLevel("UcebnaSH")
            
            else:
                popisStupka = Text(screen, "Štuparstká", size= 70)
                popisStupka.Align("center", offsetY=-300)
                popisStupka.Draw()

                popis = Text(screen, 'Pomodli se!')
                popis.Align("center", offsetY=-220)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True

        case "UcebnaSH":
            ucebnaText = Text(screen, "V učebně SH jsi uvnitř mikrovlnky našel svojí ISIS kartu", size = 40)
            ucebnaText.Align("center", 0, -200)
            ucebnaText.Draw()

            mikrovlnka.Align("center")
            mikrovlnka.Draw()

            player.magickyPrach = False
            player.isic = True
            player.stupka = False

            ucebnastupartska.isActive = True
            ucebnastupartska.Draw()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(ucebnastupartska)):
                    player.ChangeLevel("Temneulicky")

        case "RepublikaZmrzlina":
            if(player.cont):
                zmrzlinakruhac.isActive = True
                zmrzlinashop.isActive = True
                zmzlinaRepublika.isActive = True
                
                zmrzlinashop.isClickable = player.zlatak

                text = Text(screen, "Kup si zmrzlinu, pouze 1 zlaťák (+ 10 max hp)", size = 40)
                text.Align("center", offsetY = -300)
                text.Draw()
                
                player.Draw()
                zmrzlinovyStanek.Draw()
                
                zmrzlinakruhac.Draw()
                zmrzlinashop.Draw()
                zmzlinaRepublika.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(zmzlinaRepublika)):
                        player.ChangeLevel("Republika")
                    if(HasClickedOnBtn(zmrzlinakruhac)):
                        player.ChangeLevel("PredCNB")
                    if(HasClickedOnBtn(zmrzlinashop)):
                        player.healthBuffs.update({"zmrzlina":(0, 'images/zmrzlina.png', -15, 43, 0.5)})
                        player.maxHealth += 10
                        player.healthBuffs.pop("Zlatak")
                        player.zlatak = False
                
            else:
                popisZmrzka = Text(screen, 'ZMRZLINA', size = 70)
                popisZmrzka.Align("center", offsetY=-300)
                popisZmrzka.Draw()

                popis = Text(screen, 'WOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO', size = 50)
                popis.Align("center", offsetY=-200)
                popis.Draw()

                popis = Text(screen, 'YEAH BABY!', size = 50)
                popis.Align("center", offsetY=-140)
                popis.Draw()

                popis = Text(screen, "THAT'S WHAT I'VE BEEN WAITING FOR!", size = 50)
                popis.Align("center", offsetY=-80)
                popis.Draw()

                moist = Image(screen, 'images/wooyeahbaby.png', 0, 0, 1)
                moist.Align("center", -400, 200)
                moist.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
                        
        case "PredCNB":
            if(player.cont):
                CNBtn.isActive = True
                kruhacPrikop.isActive = True
                kruhacBrana.isActive = True
                kruhacZmrzlina.isActive = True

                kruhac = Image(screen, 'images/kruhac.png', 0, 0, 1)
                kruhac.Align("center")
                kruhac.Draw()
                
                CNBtn.Draw()
                kruhacPrikop.Draw()
                kruhacBrana.Draw()
                kruhacZmrzlina.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(CNBtn)):
                        player.ChangeLevel("CNB")
                    if(HasClickedOnBtn(kruhacPrikop)):
                        player.ChangeLevel("NaPrikopech")
                    if(HasClickedOnBtn(kruhacBrana)):
                        player.ChangeLevel("PrasnaBrana")
                    if(HasClickedOnBtn(kruhacZmrzlina)):
                        player.ChangeLevel("RepublikaZmrzlina")
                
            else:
                popisPredCnb = Text(screen, "Kruháč", size = 70)
                popisPredCnb.Align("center", offsetY=-300)
                popisPredCnb.Draw()

                popis = Text(screen, 'Až tě přestane bavit běhání do kola můžeš se vidat na cestu')
                popis.Align("center", offsetY=-220)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
                        
        case "CNB":
            if(player.cont): #
                player.Align("center", -200)
                player.Draw()
                banker.Draw()
                
                if not bankFight:
                    bankaFight.isActive = True
                    bankaTalk.isActive = True
                    bankaKruhak.isActive = True
                    
                    bankaTalk.isClickable = player.palladium
                    
                    bankaFight.Draw()
                    bankaTalk.Draw()
                    bankaKruhak.Draw()
                    
                    if player.kalkulacka and player.palladium:
                        player.healthBuffs.pop('palladium')
                        player.palladium = False
                        
                    if player.kalkulacka:
                        player.dmgBuffs.update({"kalkulacka":(10, 'images/kalkulacka.png', 10, 160, 0.5)})
                        
                        koupeText = Text(screen, "Dej to sem a vem si tenhle starej kšunt.", size = 40)
                        koupeText.Align("center", offsetY = -300)
                        koupeText.Draw()
                            
                        koupeText.text = "Dostal jsi kalkulačku. (+10 dmg)"
                        koupeText.size = 30
                        koupeText.Align("center", offsetY = -250)
                        koupeText.Draw()

                    else:
                        talk = Text(screen, "Chceš si půjčit?", size = 40)
                        talk.Align("center", offsetY= -300)
                        talk.Draw()

                        talk = Text(screen, "(*úrok od 33%)", size = 13)
                        talk.Align("center", 200, -290)
                        talk.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(bankaFight)):
                            bankFight = True
                            
                        if(HasClickedOnBtn(bankaTalk)):
                            player.kalkulacka = True
                            
                        if(HasClickedOnBtn(bankaKruhak)):
                            player.ChangeLevel("PredCNB")
                    
                else:
                    if(banker.isAlive):
                        attackBtn.isActive = True
                        healBtn.isActive = True
                        escapeBtn.isActive = True
                        
                        attackBtn.Draw()
                        healBtn.Draw()
                        escapeBtn.Draw()
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                                banker.TakeDmg(player.DealDamage(5, 15))
                                player.TakeDamage(banker.DealDmg(random.randrange(5, 15, 1)))
                                
                            if(HasClickedOnBtn(healBtn, False, True)): #heal
                                player.Heal()
                                
                            if(HasClickedOnBtn(escapeBtn, False, True)):
                                if(random.randrange(1, 100, 1) < player.luck): #jen nejaka sance na utek
                                    player.ChangeLevel("PredCNB")
                                    JapaneseBossMusic.stop()
                                    FunnyMusic.play()
                                    attackBtn.isActive = False
                                    healBtn.isActive = False
                                    escapeBtn.isActive = False
                                    player.Align("center", -200, -50)
                                else:
                                    player.TakeDamage(banker.DealDmg(random.randrange(5, 15, 1)))
                        
                        if event.type == pygame.MOUSEBUTTONUP:
                            attackBtn.clicked = False
                            healBtn.clicked = False
                            escapeBtn.clicked = False
                    else:
                        bankaVyhra = Text(screen, "Porazil jsi zlého Bankéře!",size=50)
                        bankaVyhra.Align("center", offsetY = -325)
                        bankaVyhra.Draw()
                        
                        bankaVyhra = Text(screen, "Získáváš jeho nejmilejší peníz.", size=40)
                        bankaVyhra.Align("center", offsetY = -275)
                        bankaVyhra.Draw()
                        
                        player.stoMil = True
                        player.dmgBuffs.update({"stoMil":(-5, 'images/100M.png', 50, 160, 0.2)})
                        
                        bankaVyhra = Text(screen, "(-5 dmg, protože je těžký. Čekáš, že to má výhody?)", size=25)
                        bankaVyhra.Align("center", offsetY = -230)
                        bankaVyhra.Draw()
                        
                        zpetBtn.isActive = True
                        zpetBtn.Draw()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(zpetBtn)):
                                player.ChangeLevel("PredCNB")
                                CNBtn.isClickable = False
                                player.Align("center", -200, -50)
                
            else:
                popisCNB = Text(screen, 'Národní Banka', size = 70)
                popisCNB.Align("center", offsetY=-300)
                popisCNB.Draw()

                popis = Text(screen, 'Dobré místo, ovládané špatnými lidmi.')
                popis.Align("center", offsetY=-220)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "PrasnaBrana":
            if(player.cont):
                if (prasnaTimer.failed):
                    
                    prasnaFail = Text(screen, "Škoda, nenašel jsi správný klíč.")
                    prasnaFail.Align("center", 0, -250)
                    prasnaFail.Draw()
                    kruhacBrana.isClickable = False
                    
                    zpetBtn.isActive = True
                    zpetBtn.Draw()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(zpetBtn)):
                            player.ChangeLevel("PredCNB")
                
                elif (prasnaTimer.passed):
                    prasna = Text(screen, "Otevřel jsi dveře a našel termit (ten co dokáže roztavit zamek).")
                    prasna.Align("center", 0, -250)
                    prasna.Draw()
                    kruhacBrana.isClickable = False
                    player.magickyPrach = True
                    
                    zpetBtn.isActive = True
                    zpetBtn.Draw()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(zpetBtn)):
                            player.ChangeLevel("PredCNB")
                        
                else:
                    pozadi.Draw()
                    prasnaTimer.Draw(i, i)
                
                    prasnaKlic.isActive = True
                    prasnaKlic.Draw()
                    klic.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(prasnaKlic)):
                            prasnaTimer.ConditionMet()
            else:
                popisBrana = Text(screen, "Najdi spravný klíč.")
                popisBrana.Align("center", offsetY=-300)
                popisBrana.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
            
        case "NaPrikopech":
            if(player.cont):
                prikopCasino.isActive = True
                prikopUlice.isActive = True
                prikopLego.isActive = True
                prikopZmrzlina.isActive = True

                prikop = Image(screen, 'images/prikop.png', 0, 0, 1)
                prikop.Align("center")
                prikop.Draw()
                
                prikopCasino.Draw()
                prikopUlice.Draw()
                prikopLego.Draw()
                prikopZmrzlina.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(prikopCasino)):
                        player.ChangeLevel("Casino")
                    if(HasClickedOnBtn(prikopUlice)):
                        player.ChangeLevel("VelkaUlice")
                        priselZNaPrikopech = True
                    if(HasClickedOnBtn(prikopLego)):
                        player.ChangeLevel("Lego")
                    if(HasClickedOnBtn(prikopZmrzlina)):
                        player.ChangeLevel("PredCNB")
                
            else:
                popisNaPrikopech = Text(screen, "Na Příkopech", size = 70)
                popisNaPrikopech.Align("center", offsetY=-300)
                popisNaPrikopech.Draw()

                popis = Text(screen, 'Kde jsou ty příkopy?')
                popis.Align("center", offsetY=-220)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "Casino":
            if(player.cont):
                ruleta.Draw()
                prikopCasino.isClickable = not tocil
                if not tocil:
                    casinoVen.isClickable = False
                    casinoVen.isActive = True
                    casinoZelena.isActive = True
                    casinoCervena.isActive = True
                    casinoCerna.isActive = True
                    casinoVen.Draw()
                    casinoZelena.Draw()
                    casinoCervena.Draw()
                    casinoCerna.Draw()
                
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(casinoZelena)):
                            tocil = True
                            if(outcome == "zelena"):
                                vyhral = True
                                zelena = True
                                player.luck += 25
                        if(HasClickedOnBtn(casinoCervena)):
                            tocil = True
                            if(outcome == "cervena"):
                                vyhral = True
                                player.luck += 10
                        if(HasClickedOnBtn(casinoCerna)):
                            tocil = True
                            if(outcome == "cerna"):
                                vyhral = True
                                player.luck += 10
                else:
                    casinoVen.isClickable = True
                    casinoVen.Draw()
                    ruletteBall.Draw()
                    if vyhral and zelena:
                        vysledek = Text(screen, "WOW VSADIL JSI SPRÁVNĚ NA ZELENOU!")
                        vysledek.Align("center", offsetY=-300)
                        vysledek.Draw()
                        
                        player.healthBuffs.update({"ZlatyCrytlistek":(0, 'images/goldluck.png', 33, 60, 0.125)})
                        
                        vysledek = Text(screen, "Dostáváš zlatý čtyřlístek. (+25 luck)")
                        vysledek.Align("center", offsetY=-250)
                        vysledek.Draw()
                        
                    elif vyhral and not zelena:
                        vysledek = Text(screen, "WOW VSADIL JSI SPRÁVNĚ!")
                        vysledek.Align("center", offsetY=-300)
                        vysledek.Draw()
                        
                        player.healthBuffs.update({"ZelenyCrytlistek":(0, 'images/luck.png', 35, 60, 0.1)})
                        player.Align("center", -400)
                        player.Draw()
                        vysledek = Text(screen, "Dostáváš čtyřlístek. (+10 luck)")
                        vysledek.Align("center", offsetY=-250)
                        vysledek.Draw()
                        player.Align("center", -200)
                        
                    else: 
                        vysledek = Text(screen, "Škoda vsadil jsi špatně")
                        vysledek.Align("center", offsetY=-300)
                        vysledek.Draw()
                        
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(casinoVen)):
                            player.ChangeLevel("NaPrikopech")
                
            else:
                popisCasina = Text(screen, "Vsaď si a toč :D", size = 70)
                popisCasina.Align("center", offsetY=-300)
                popisCasina.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "Lidl": #spatny pocit, zabil jsi duchodce se schizofrenii
            #zmena hudby
            FunnyMusic.stop()
            JapaneseBossMusic.play()
            #bossfight az po precteni
            if(player.cont):
                #pokud jeste neporazil tak bossfight
                if(slevovyKral.isAlive):
                    slevovyKral.Draw()
                    player.Draw()
                    
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                            slevovyKral.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(slevovyKral.DealDmg(random.randrange(5, 15, 1)))
                            
                        if(HasClickedOnBtn(healBtn, False, True)): #heal
                            player.Heal()
                            
                        if(HasClickedOnBtn(escapeBtn, False, True)):
                            if(random.randrange(1, 100, 1) < player.luck): #jen nejaka sance na utek
                                player.ChangeLevel("PredMyslbek")
                                JapaneseBossMusic.stop()
                                FunnyMusic.play()
                                attackBtn.isActive = False
                                healBtn.isActive = False
                                escapeBtn.isActive = False
                            else:
                                player.TakeDamage(slevovyKral.DealDmg(random.randrange(5, 15, 1)))
                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        attackBtn.clicked = False
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    txt = Text(screen, 'Porazil jsi Slevového krále', size=40)
                    txt.Align("center", 200, -100)
                    txt.Draw()
                    
                    txt = Text(screen, 'Dostáváš špatný pocit.', size=40)
                    txt.Align("center", 200, 0)
                    txt.Draw()
                    
                    txt = Text(screen, '(Zabil jsi důchodce se schizofrenií.)')
                    txt.Align("center", 200, 50)
                    txt.Draw()
                    
                    player.Align("center", -400)
                    player.Draw()
                    
                    zpetBtn.isActive = True
                    zpetBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(zpetBtn)):
                            player.ChangeLevel("PredMyslbek")
                            player.Align("center", -200, -50)
                            JapaneseBossMusic.stop()
                            FunnyMusic.play()
                            krizovatkaLidl.isClickable = False
                
            else:
                popisKral = Text(screen, "Vejdeš do Lidlu a potkáš milého dědečka, ale něco se ti na něm nezdá...", size = 37)
                popisKral.Align("center", offsetY=-300)
                popisKral.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
                        
        case "PredMyslbek":
            if player.cont:
                krizovatkaLidl.isActive = True
                krizovatkaMyslbek.isActive = True
                krizovatkaUlice.isActive = True
                krizovatkaPanska.isActive = True

                krizovatkaLidl.isClickable = slevovyKral.isAlive

                kriz = Image(screen, 'images/kriz.png', 0, 0, 1)
                kriz.Align("center")
                kriz.Draw()
                
                krizovatkaLidl.Draw()
                krizovatkaMyslbek.Draw()
                krizovatkaUlice.Draw()
                krizovatkaPanska.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(krizovatkaLidl)):
                            player.ChangeLevel("Lidl")
                        if(HasClickedOnBtn(krizovatkaMyslbek)):
                            player.ChangeLevel("Myslbek")
                        if(HasClickedOnBtn(krizovatkaUlice)):
                            player.ChangeLevel("VelkaUlice")
                            priselZNaPrikopech = False
                        if(HasClickedOnBtn(krizovatkaPanska)):
                            player.ChangeLevel("Panska")
            
            else:
                popisPredMyslbek = Text(screen, "Křižovatka před Myslbekem", size = 70)
                popisPredMyslbek.Align("center", offsetY=-300)
                popisPredMyslbek.Draw()

                popis = Text(screen, 'Mysly zpátky, na to jak se rozdělily křížové výpravy.')
                popis.Align("center", offsetY=-220)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
                        
        case "Myslbek":
            #zmena hudby
            FunnyMusic.stop()
            JapaneseBossMusic.play()
            #bossfight az po precteni
            if(player.cont):
                #pokud jeste neporazil tak bossfight
                if(hugo.isAlive):
                    hugo.Draw()
                    player.Draw()
                    
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                            hugo.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(hugo.DealDmg(random.randrange(5, 15, 1)))
                            
                        if(HasClickedOnBtn(healBtn, False, True)): #heal
                            player.Heal()
                            
                        if(HasClickedOnBtn(escapeBtn, False, True)):
                            if(random.randrange(1, 100, 1) < player.luck): #jen nejaka sance na utek
                                player.ChangeLevel("PredMyslbek")
                                JapaneseBossMusic.stop()
                                FunnyMusic.play()
                                attackBtn.isActive = False
                                healBtn.isActive = False
                                escapeBtn.isActive = False
                                
                            else:
                                player.TakeDamage(hugo.DealDmg(random.randrange(5, 15, 1)))
                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        attackBtn.clicked = False
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    txt = Text(screen, 'Porazil jsi Huga', size=40)
                    txt.Align("center", 200, -100)
                    txt.Draw()
                    
                    txt = Text(screen, 'Dostáváš +20 max HP.', size=35)
                    txt.Align("center", 200, 0)
                    txt.Draw()
                    
                    txt = Text(screen, '(Snědl jsi ho)')
                    txt.Align("center", 200, 50)
                    txt.Draw()
                    
                    player.Align("center", -400)
                    player.Draw()
                    
                    myslbekkrizovatka.isActive = True
                    myslbekkrizovatka.Draw()
                    myslbekUlicky.isActive = True
                    myslbekUlicky.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(myslbekkrizovatka)):
                            player.ChangeLevel("PredMyslbek")
                            player.Align("center", -200, -50)
                            JapaneseBossMusic.stop()
                            FunnyMusic.play()
                            player.maxHealth += 20
                            
                        if(HasClickedOnBtn(myslbekUlicky)):
                            player.ChangeLevel("Temneulicky")
                            player.Align("center", -200, -50)
                            JapaneseBossMusic.stop()
                            FunnyMusic.play()
                            player.maxHealth += 30
                
            else:
                popisMyslbek = Text(screen, "Vejdeš do pasáže Myslbek a vidíš pohledného mladíka, na kterém ti něco vadí...")
                popisMyslbek.Align("center", offsetY=-200)
                popisMyslbek.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "Kostel":
            if player.cont:
                player.Draw()
                priest.Draw()
                kostelZpatky.isActive = True
                kostelPomodlit.isActive = True
                kostelUtok.isActive = True
                
                kostelPomodlit.isClickable = not pomodlil
                kostelUtok.isClickable = not zautocilNaKneze
                
                kostelZpatky.Draw()
                kostelPomodlit.Draw()
                kostelUtok.Draw()
                knezText = Text(screen, "", size = 30)
                knezText.Align("center", offsetY = -300)
                
                if not pomodlil and not zautocilNaKneze:
                    knezText.text = "Synu, můžeš se tu vklidu pomodlit."
                    knezText.Align("center", offsetY = -300)
                    knezText.Draw()
                
                elif pomodlil and not zautocilNaKneze:
                    knezText.text = "Dobře jsi udělal, nechť je na tebe bůh milý."
                    knezText.Align("center", offsetY = -300)
                    knezText.Draw()
                    
                    knezText.text = "(+10 luck)" 
                    knezText.Align("center", offsetY=-250)
                    knezText.Draw()
                    knezText.Align("center", offsetY=-300)
                    
                
                elif zautocilNaKneze:
                    knezText.text = "Proč toto děláš, Synu?" 
                    knezText.Align("center", offsetY = -300)
                    knezText.Draw()
                    
                    knezText.text = "(-30 luck)" 
                    knezText.Align("center", offsetY=-250)
                    knezText.Draw()
                    knezText.Align("center", offsetY=-300)
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(kostelZpatky)):
                        player.ChangeLevel("Temneulicky")
                    if(HasClickedOnBtn(kostelPomodlit)):
                        player.luck += 10
                        pomodlil = True
                    if(HasClickedOnBtn(kostelUtok)):
                        player.luck -= 30
                        pomodlil = True
                        zautocilNaKneze = True
            else:
                popisKostel = Text(screen, "Vejdeš do kostela a přijdeš za knězem, u kterého se můžes pomodlit.", size= 35)
                popisKostel.Align("center", offsetY=-200)
                popisKostel.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "VelkaUlice":
            if player.cont:
                velkaUcicePredMyslbek.isActive = True
                velkaUciceNaPrikopech.isActive = True
                velkaUciceLeva.isActive = True
                velkaUcicePrava.isActive = True

                popis = Text(screen, 'Vyber si jakou stranou ulice půjdeš')
                popis.Align("center", offsetY=-300)
                popis.Draw()

                ulice = Image(screen, 'images/ulice.png', 0, 0, 1)
                ulice.Align("center")
                ulice.Draw()
                    
                velkaUcicePredMyslbek.isClickable = not priselZNaPrikopech
                velkaUciceNaPrikopech.isClickable = priselZNaPrikopech
                    
                velkaUcicePredMyslbek.Draw()
                velkaUciceNaPrikopech.Draw()
                velkaUciceLeva.Draw()
                velkaUcicePrava.Draw()
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(velkaUcicePredMyslbek)):
                        player.ChangeLevel("PredMyslbek")
                    if(HasClickedOnBtn(velkaUciceNaPrikopech)):
                        player.ChangeLevel("NaPrikopech")
                    if(HasClickedOnBtn(velkaUcicePrava)):
                        player.ChangeLevel("Prava")
                    if(HasClickedOnBtn(velkaUciceLeva)):
                        player.ChangeLevel("Leva")

                
            
            else:
                popisVelkeUlice = Text(screen, "Velká Ulice schovaná v mlze", size = 70)
                popisVelkeUlice.Align("center", offsetY=-300)
                popisVelkeUlice.Draw()

                popis = Text(screen, 'Můžeš vyzkoušet tu mlhu krájet.')
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, 'Ale pozor uprostřed ulice je propast hluboká až do Afriky.')
                popis.Align("center", offsetY=-180)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "Prava":
            if(player.cont):
                    gentleMan.Draw()
                    player.Draw()
                    if not dostalHpGentle:
                        gentleText = Text(screen, "Potkal jsi velmi milého pána, který ti dal chuť do života.", size = 40)
                        gentleText.Align("center", offsetY=-300)
                        gentleText.Draw()
                        
                        gentleText.text = "(+5 max HP)"
                        gentleText.Align("center", offsetY=-250)
                        gentleText.Draw()
                        
                    else:
                        gentleText = Text(screen, "Už jsi zde byl.", size = 40)
                        gentleText.Align("center", offsetY=-300)
                        gentleText.Draw()
                        
                        gentleText.text = "(Nic nedostáváš)"
                        gentleText.Align("center", offsetY=-250)
                        gentleText.Draw()
                    
                    velkaUcicePredMyslbek.isActive = True
                    velkaUciceNaPrikopech.isActive = True
                    velkaUcicePredMyslbek.isClickable = True
                    velkaUciceNaPrikopech.isClickable = True
                    velkaUcicePredMyslbek.Draw()
                    velkaUciceNaPrikopech.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(velkaUcicePredMyslbek)):
                            player.ChangeLevel("PredMyslbek")
                            if(not dostalHpGentle):
                                player.maxHealth += 5
                                dostalHpGentle = True
                            
                        if(HasClickedOnBtn(velkaUciceNaPrikopech)):
                            player.ChangeLevel("NaPrikopech")
                            if(not dostalHpGentle):
                                player.maxHealth += 5
                                dostalHpGentle = True
                        

            else:
                popisPrava = Text(screen, "Po dlouhé cestě vídíš v dáli siluetu", size = 70)
                popisPrava.Align("center", offsetY=-300)
                popisPrava.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
                        
        case "Leva":
            FunnyMusic.stop()
            JapaneseBossMusic.play()
            #bossfight az po precteni
            if(player.cont):
                #pokud jeste neporazil tak bossfight
                if(cernoBoss.isAlive):
                    cernoBoss.Draw()
                    player.Draw()
                    
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                            cernoBoss.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(cernoBoss.DealDmg(random.randrange(5, 15, 1)))
                            
                        if(HasClickedOnBtn(healBtn, False, True)): #heal
                            player.Heal()
                            
                        if(HasClickedOnBtn(escapeBtn, False, True)):
                            if(random.randrange(1, 100, 1) < player.luck): #jen nejaka sance na utek
                                if priselZNaPrikopech:
                                    player.ChangeLevel("NaPrikopech")
                                else:
                                    player.ChangeLevel("PredMyslbek")
                                JapaneseBossMusic.stop()
                                FunnyMusic.play()
                                attackBtn.isActive = False
                                healBtn.isActive = False
                                escapeBtn.isActive = False
                            else:
                                player.TakeDamage(cernoBoss.DealDmg(random.randrange(5, 15, 1)))
                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        attackBtn.clicked = False
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    txt = Text(screen, 'Porazil jsi agresivního orangutana.', size=50)
                    txt.Align("center", 200, -100)
                    txt.Draw()
                    
                    txt = Text(screen, 'Dostáváš skvělý pocit', size=40)
                    txt.Align("center", 200, 0)
                    txt.Draw()
                    
                    txt = Text(screen, '(+6.9 max hp, zabil jsi krvelačnou bestii)')
                    txt.Align("center", 200, 50)
                    txt.Draw()
                    
                    player.Align("center", -400)
                    player.Draw()
                    
                    velkaUcicePredMyslbek.isActive = True
                    velkaUciceNaPrikopech.isActive = True
                    velkaUcicePredMyslbek.isClickable = True
                    velkaUciceNaPrikopech.isClickable = True
                    velkaUcicePredMyslbek.Draw()
                    velkaUciceNaPrikopech.Draw()
                    
                    if(not cernoBoss.gaveReward):
                        player.maxHealth += 6.9
                        cernoBoss.gaveReward = True
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(velkaUciceNaPrikopech)):
                            player.ChangeLevel("NaPrikopech")
                            player.Align("center", -200, -50)
                            JapaneseBossMusic.stop()
                            FunnyMusic.play()
                        if(HasClickedOnBtn(velkaUcicePredMyslbek)):
                            player.ChangeLevel("PredMyslbek")
                            player.Align("center", -200, -50)
                            JapaneseBossMusic.stop()
                            FunnyMusic.play()
                            
            else:
                popisLeva = Text(screen, "Po dlouhé cestě vídíš v dáli siluetu", size = 70)
                popisLeva.Align("center", offsetY=-300)
                popisLeva.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
                        
        case "Lego": #rytir
            #zmena hudby
            FunnyMusic.stop()
            MedievalMusic.play()
            #bossfight az po precteni
            if(player.cont):
                #pokud jeste neporazil tak bossfight
                if(knight.isAlive):
                    knight.Draw()
                    player.Draw()
                    
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                            knight.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(knight.DealDmg(random.randrange(5, 15, 1)))
                            
                        if(HasClickedOnBtn(healBtn, False, True)): #heal
                            player.Heal()
                            
                        if(HasClickedOnBtn(escapeBtn, False, True)):
                            if(random.randrange(1, 100, 1) < player.luck): #jen nejaka sance na utek
                                player.ChangeLevel("NaPrikopech")
                                MedievalMusic.stop()
                                FunnyMusic.play()
                                attackBtn.isActive = False
                                healBtn.isActive = False
                                escapeBtn.isActive = False
                            else:
                                player.TakeDamage(knight.DealDmg(random.randrange(5, 15, 1)))
                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        attackBtn.clicked = False
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    txt = Text(screen, 'Porazil jsi beznohého Rytíře!', size=40)
                    txt.Align("center", 200, -100)
                    txt.Draw()

                    txt = Text(screen, '(nejsme sponzorovaní)', size=40)
                    txt.Align("center", 200, -50)
                    txt.Draw()
                    
                    txt = Text(screen, 'Dostáváš část rytířova armoru.', size=40)
                    txt.Align("center", 200, 0)
                    txt.Draw()
                    
                    txt = Text(screen, '(-5 příchozího damage)')
                    txt.Align("center", 200, 50)
                    txt.Draw()
                    
                    player.armor.update({"KnightThing":(5, 'images/legoarmor.png', 0, 35, 0.4)})
                    player.Align("center", -400)
                    player.Draw()
                    
                    zpetBtn.isActive = True
                    zpetBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(zpetBtn)):
                            player.ChangeLevel("NaPrikopech")
                            player.Align("center", -200, -50)
                            MedievalMusic.stop()
                            FunnyMusic.play()
                            prikopLego.isClickable = False
                
            else:
                popislego = Text(screen, "Leg0 store", size = 70)
                popislego.Align("center", offsetY=-300)
                popislego.Draw()

                popis = Text(screen, 'Copyright jim sežral všechny nohy.')
                popis.Align("center", offsetY=-220)
                popis.Draw()

                popis = Text(screen, 'A proto beznohý ritíř chce zabít všechny co příjdou do obchodu.')
                popis.Align("center", offsetY=-180)
                popis.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "Maturita":
            FunnyMusic.stop()
            Halloween.play()
            print(maturita.health)
            
            if player.cont:
                
                if(maturita.health > 250):
                    player.Draw()
                    maturita.Draw()
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    escapeBtn.isClickable = False
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                        
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                            pass
                                
                        if(HasClickedOnBtn(healBtn, False, True)): #heal
                            pass
                        
                    if event.type == pygame.MOUSEBUTTONUP:
                        if(attackBtn.clicked):
                            maturita.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(maturita.DealDmg(random.randrange(5, 15, 1)))
                        attackBtn.clicked = False
                        if(healBtn.clicked):
                            player.Heal()
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                        
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                elif(maturita.health < 250 and maturita.health > 100):
                    print(otazka)
                    match(otazka):
                        case 0:
                            hadankaMaturita = Text(screen, "Kolik bitů se vejde do 1 bajtu?")
                            hadankaMaturita.Align("center", offsetY=-275)
                            hadankaMaturita.Draw()
                            
                            TimerMat.Draw(i, i)
                            odpovedA.isActive = True
                            odpovedA.text = "8"
                            odpovedA.Draw()
                            
                            odpovedB.isActive = True
                            odpovedB.text = "1Kb"
                            odpovedB.Draw()
                            
                            odpovedC.isActive = True
                            odpovedC.text = "1000"
                            odpovedC.Draw()
                            
                            if(TimerMat.failed):
                                otazka += 0.25
                                
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(odpovedA, True, True)):
                                    pass
                                if(HasClickedOnBtn(odpovedB, True, True)):
                                    pass
                                if(HasClickedOnBtn(odpovedC, True, True)):
                                    pass
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                if(odpovedA.clicked):
                                    otazka += 0.5
                                    TimerMat.ConditionMet()

                                    odpovedA.clicked = False
                                if(odpovedB.clicked):
                                    odpovedB.clicked = False
                                    otazka += 0.25
                                    TimerMat.ConditionMet()
                                if(odpovedC.clicked):
                                    odpovedC.clicked = False
                                    otazka += 0.25
                                    TimerMat.ConditionMet()

                                
                        case 0.25:
                            hadanka = Text(screen, "Achjo.. ty ses na to ani nepodíval co?", size=50)
                            hadanka.Align("center", offsetY=-200)
                            hadanka.Draw()
                            
                            zpetBtn.isActive = True
                            zpetBtn.text = "Dal"
                            zpetBtn.Draw()
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                    otazka += 0.75
                                    zpetBtn.text = "Zpět"
                                    TimerMat.Reset()
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                zpetBtn.clicked = False
                                
                        case 0.5:
                            hadanka = Text(screen, "Správně, tady se někdo učil.", size=50)
                            hadanka.Align("center", offsetY=-200)
                            hadanka.Draw()
                            
                            zpetBtn.isActive = True
                            zpetBtn.text = "Dal"
                            zpetBtn.Draw()
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                    otazka += 0.5
                                    spravneOdpovedi += 1
                                    zpetBtn.text = "Zpět"
                                    TimerMat.Reset()
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                zpetBtn.clicked = False
                                
                        case 1:
                            hadankaMaturita = Text(screen, "Kolik částic je ve vesmíru?")
                            hadankaMaturita.Align("center", offsetY=-275)
                            hadankaMaturita.Draw()
                            
                            TimerMat.Draw(i, i)
                            odpovedA.isActive = True
                            odpovedA.text = "Hodně"
                            odpovedA.Draw()
                            
                            odpovedB.isActive = True
                            odpovedB.text = "Málo"
                            odpovedB.Draw()
                            
                            odpovedC.isActive = True
                            odpovedC.text = "Tak akorát"
                            odpovedC.Draw()
                            
                            if(TimerMat.failed):
                                otazka += 0.25
                                
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(odpovedA, True, True)):
                                    pass
                                if(HasClickedOnBtn(odpovedB, True, True)):
                                    pass
                                if(HasClickedOnBtn(odpovedC, True, True)):
                                    pass
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                if(odpovedC.clicked):
                                    otazka += 0.5
                                    TimerMat.ConditionMet()
                                    odpovedC.clicked = False
                                if(odpovedB.clicked):
                                    odpovedB.clicked = False
                                    otazka += 0.25
                                    TimerMat.ConditionMet()
                                if(odpovedA.clicked):
                                    odpovedA.clicked = False
                                    otazka += 0.25
                                    TimerMat.ConditionMet()
                        
                        case 1.25:
                            hadanka = Text(screen, "To není tak úplně pravda, zamysli se než odpovíš.", size=50)
                            hadanka.Align("center", offsetY=-200)
                            hadanka.Draw()
                            
                            zpetBtn.isActive = True
                            zpetBtn.text = "Dal"
                            zpetBtn.Draw()
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                    otazka += 0.75
                                    zpetBtn.text = "Zpět"
                                    TimerMat.Reset()
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                zpetBtn.clicked = False
                        
                        case 1.5:
                            hadanka = Text(screen, "Hmm, to jsem od tebe nečekala.", size=50)
                            hadanka.Align("center", offsetY=-200)
                            hadanka.Draw()
                            
                            zpetBtn.isActive = True
                            zpetBtn.text = "Dal"
                            zpetBtn.Draw()
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                    otazka += 0.5
                                    spravneOdpovedi += 1
                                    zpetBtn.text = "Zpět"
                                    TimerMat.Reset()
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                zpetBtn.clicked = False
                                
                        case 2:
                            hadankaMaturita = Text(screen, "Co je smyslem života?")
                            hadankaMaturita.Align("center", offsetY=-275)
                            hadankaMaturita.Draw()
                            
                            TimerMat.Draw(i, i)
                            odpovedA.isActive = True
                            odpovedA.text = "Láska"
                            odpovedA.Draw()
                            
                            odpovedB.isActive = True
                            odpovedB.text = "42"
                            odpovedB.Draw()
                            
                            odpovedC.isActive = True
                            odpovedC.text = "Úspěch"
                            odpovedC.Draw()
                            
                            if(TimerMat.failed):
                                otazka += 0.25
                                
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(odpovedA, True, True)):
                                    pass
                                if(HasClickedOnBtn(odpovedB, True, True)):
                                    pass
                                if(HasClickedOnBtn(odpovedC, True, True)):
                                    pass
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                if(odpovedB.clicked):
                                    otazka += 0.5
                                    TimerMat.ConditionMet()
                                    odpovedB.clicked = False
                                if(odpovedC.clicked):
                                    odpovedC.clicked = False
                                    otazka += 0.25
                                    TimerMat.ConditionMet()
                                if(odpovedA.clicked):
                                    odpovedA.clicked = False
                                    otazka += 0.25
                                    TimerMat.ConditionMet()
                                
                        case 2.25:
                            hadanka = Text(screen, "To není tak úplně pravda, zamysli se než odpovíš.", size=50)
                            hadanka.Align("center", offsetY=-200)
                            hadanka.Draw()
                            
                            zpetBtn.isActive = True
                            zpetBtn.text = "Dal"
                            zpetBtn.Draw()
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                    maturita.health = 100
                                    TimerMat.Reset()
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                if(zpetBtn.clicked):
                                    zpetBtn.clicked = False
                                
                        case 2.5:
                            hadanka = Text(screen, "No dobře, tak tohle asi umíš pojďme k něčemu jinému.", size=40)
                            hadanka.Align("center", offsetY=-200)
                            hadanka.Draw()
                            
                            zpetBtn.isActive = True
                            zpetBtn.text = "Dal"
                            zpetBtn.Draw()
                            if event.type == pygame.MOUSEBUTTONDOWN:
                                if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                    maturita.health = 100
                                    TimerMat.Reset()
                                    
                            if event.type == pygame.MOUSEBUTTONUP:
                                if(zpetBtn.clicked):
                                    zpetBtn.clicked = False
                        
                        case _:
                            print("DOWAO DNMAWI AWN OAWNOI DBNAWU DUB AWIUBE")
                        
                elif(maturita.health > 50):
                    if(podCtvrt):
                        match(otazka):
                            case 0: 
                                hadanka = Text(screen, "Kdo napsal Švejka?", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                TimerMat.Draw(i, i)
                                quickTimeMat.isActive = True
                                quickTimeMat.text = "Hašek"
                                quickTimeMat.Draw()
                                
                                wrongTimeMat.isActive = True
                                wrongTimeMat.text = "Hrášek"
                                wrongTimeMat.Draw()
                                
                                if (TimerMat.failed):
                                    otazka += 0.25
                                
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(quickTimeMat)):
                                        TimerMat.ConditionMet()
                                        TimerMat.Reset()
                                        otazka += 0.5
                                        wrongTimeMat.isActive = False
                                        zpetBtn.clicked = False
                                    if(HasClickedOnBtn(wrongTimeMat)):
                                        TimerMat.ConditionMet()
                                        TimerMat.Reset()
                                        otazka += 0.25
                                        quickTimeMat.isActive = False
                                        zpetBtn.clicked = False
                                        
                            case 0.25:
                                hadanka = Text(screen, "Tys to opravdu nečetl?", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                zpetBtn.isActive = True
                                zpetBtn.text = "Dal"
                                zpetBtn.Draw()
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                        zpetBtn.text = "Zpět"
                                        
                                if event.type == pygame.MOUSEBUTTONUP:
                                    if(zpetBtn.clicked):
                                        otazka += 0.75
                                        zpetBtn.clicked = False
                                    
                            case 0.5:
                                hadanka = Text(screen, "Dobře dobře...", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                zpetBtn.isActive = True
                                zpetBtn.text = "Dal"
                                zpetBtn.Draw()
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                        zpetBtn.text = "Zpět"
                                        
                                if event.type == pygame.MOUSEBUTTONUP:
                                    if(zpetBtn.clicked):
                                        otazka += 0.5
                                        zpetBtn.clicked = False
                            
                            case 1: 
                                hadanka = Text(screen, "Proč?", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                TimerMat.Draw(i, i)
                                quickTimeMat.isActive = True
                                quickTimeMat.posx = Quick2x
                                quickTimeMat.posy = Quick2y
                                quickTimeMat.text = "Ano"
                                quickTimeMat.Draw()
                                
                                wrongTimeMat.isActive = True
                                wrongTimeMat.posx = Wrong2x
                                wrongTimeMat.posy = Wrong2y
                                wrongTimeMat.text = "Ne"
                                wrongTimeMat.Draw()
                                
                                if (TimerMat.failed):
                                    otazka += 0.25
                                
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(quickTimeMat)):
                                        TimerMat.ConditionMet()
                                        TimerMat.Reset()
                                        otazka += 0.5
                                        wrongTimeMat.isActive = False
                                    if(HasClickedOnBtn(wrongTimeMat)):
                                        TimerMat.ConditionMet()
                                        TimerMat.Reset()
                                        otazka += 0.25
                                        quickTimeMat.isActive = False
                            case 1.25:
                                hadanka = Text(screen, "To tě škola opravdu nic nenaučila?", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                zpetBtn.isActive = True
                                zpetBtn.text = "Dal"
                                zpetBtn.Draw()
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                        zpetBtn.text = "Zpět"
                                        
                                if event.type == pygame.MOUSEBUTTONUP:
                                    if(zpetBtn.clicked):
                                        otazka += 0.75
                                        zpetBtn.clicked = False
                                    
                            case 1.5:
                                hadanka = Text(screen, "No tak aspoň tohle umíš", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                zpetBtn.isActive = True
                                zpetBtn.text = "Dal"
                                zpetBtn.Draw()
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                        zpetBtn.text = "Zpět"
                                        
                                if event.type == pygame.MOUSEBUTTONUP:
                                    if(zpetBtn.clicked):
                                        otazka += 0.5
                                        spravneOdpovedi += 1
                                        zpetBtn.clicked = False
                                    
                            case 2: 
                                hadanka = Text(screen, "Kdo má vždy pravdu?", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                TimerMat.Draw(i, i)
                                quickTimeMat.isActive = True
                                quickTimeMat.posx = Quick3x
                                quickTimeMat.posy = Quick3y
                                quickTimeMat.text = "Stenly"
                                quickTimeMat.Draw()
                                
                                wrongTimeMat.isActive = True
                                wrongTimeMat.posx = Wrong3x
                                wrongTimeMat.posy = Wrong3y
                                wrongTimeMat.text = "Já"
                                wrongTimeMat.Draw()
                                
                                if (TimerMat.failed):
                                    otazka += 0.25
                                
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(quickTimeMat)):
                                        TimerMat.ConditionMet()
                                        TimerMat.Reset()
                                        otazka += 0.5
                                        wrongTimeMat.isActive = False
                                    if(HasClickedOnBtn(wrongTimeMat)):
                                        TimerMat.ConditionMet()
                                        TimerMat.Reset()
                                        otazka += 0.25
                                        quickTimeMat.isActive = False
                            case 2.25:
                                hadanka = Text(screen, "Asi jsme tady opravdu selhali...", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                zpetBtn.isActive = True
                                zpetBtn.text = "Dal"
                                zpetBtn.Draw()
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                        zpetBtn.text = "Zpět"
                                        
                                if event.type == pygame.MOUSEBUTTONUP:
                                    if(zpetBtn.clicked):
                                        maturita.health = 49
                                        zpetBtn.clicked = False
                                    
                            case 2.5:
                                hadanka = Text(screen, "No vida, alespoň něco v té hlavě máš.", size=50)
                                hadanka.Align("center", offsetY=-200)
                                hadanka.Draw()
                                
                                zpetBtn.isActive = True
                                zpetBtn.text = "Dal"
                                zpetBtn.Draw()
                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if(HasClickedOnBtn(zpetBtn, changeClicked=True)):
                                        zpetBtn.text = "Zpět"
                                        
                                if event.type == pygame.MOUSEBUTTONUP:
                                    if(zpetBtn.clicked):
                                        maturita.health = 49
                                        spravneOdpovedi += 1
                                    zpetBtn.clicked = False
                    else:
                        popisQuickTime = Text(screen, "Tak teď trošku zrychlíme.")
                        popisQuickTime.Align("center", offsetY=-300)
                        popisQuickTime.Draw()
                        
                        continueBtn.isActive = True
                        continueBtn.Align("center", 0, -80)
                        continueBtn.Draw()
                        
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if(HasClickedOnBtn(continueBtn)):
                                podCtvrt = True
                                otazka = 0
                                
                elif(maturita.isAlive):
                    player.Draw()
                    maturita.Draw()
                    attackBtn.isActive = True
                    healBtn.isActive = True
                    escapeBtn.isActive = True
                    escapeBtn.isClickable = False
                    
                    attackBtn.Draw()
                    healBtn.Draw()
                    escapeBtn.Draw()
                        
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(attackBtn, False, True)):    #attack
                            pass
                                
                        if(HasClickedOnBtn(healBtn, False, True)): #heal
                            pass
                        
                    if event.type == pygame.MOUSEBUTTONUP:
                        if(attackBtn.clicked):
                            maturita.TakeDmg(player.DealDamage(5, 15))
                            player.TakeDamage(maturita.DealDmg(random.randrange(5, 15, 1)))
                        attackBtn.clicked = False
                        if(healBtn.clicked):
                            player.Heal()
                        healBtn.clicked = False
                        escapeBtn.clicked = False
                
                else:
                    attackBtn.isActive = False
                    healBtn.isActive = False
                    escapeBtn.isActive = False
                    
                    player.ChangeLevel("Konec")
            
            else:
                popisMaturita = Text(screen, "Nadešel čas na to abys předvedl co ses naučil", size = 50)
                popisMaturita.Align("center", offsetY=-300)
                popisMaturita.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "Konec":
            if(player.cont):
                if(spravneOdpovedi > 2):
                    FunnyMusic.stop()
                    VyhraMusic.play()
                    prohralText = Text(screen, "Prošel jsi maturitou!", size=70)
                    prohralText.Align("center", 0 , -150)
                    prohralText.Draw()
                    
                    prohralText = Text(screen, "Jsi volný!", size=50)
                    prohralText.Align("center", 0, -50)
                    prohralText.Draw()
                    
                    gameOverBtn.isActive = True
                    gameOverBtn.Align("center", offsetY=250)
                    gameOverBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(gameOverBtn)):
                            pygame.quit()
                            pygame.QUIT
                                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        gameOverBtn.clicked = False
                else:
                    FunnyMusic.stop()
                    SadMusic.play()
                    prohralText = Text(screen, "Neprošel jsi maturitou!", size=70)
                    prohralText.Align("center")
                    prohralText.Draw()
                    
                    gameOverBtn.isActive = True
                    gameOverBtn.Align("center", offsetY=250)
                    gameOverBtn.Draw()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if(HasClickedOnBtn(gameOverBtn)):
                            pygame.quit()
                            pygame.QUIT
                                    
                    if event.type == pygame.MOUSEBUTTONUP:
                        gameOverBtn.clicked = False
            else:
                popisKonec = Text(screen, "Konec")
                popisKonec.Align("center", offsetY=-300)
                popisKonec.Draw()
                
                continueBtn.isActive = True
                continueBtn.Draw()
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if(HasClickedOnBtn(continueBtn)):
                        player.cont = True
        
        case "lost":
            SadMusic.play()
            prohralText = Text(screen, "PROHRÁL JSI :(", size=70)
            prohralText.Align("center")
            prohralText.Draw()
            
            gameOverBtn.isActive = True
            gameOverBtn.Align("center", offsetY=250)
            gameOverBtn.Draw()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if(HasClickedOnBtn(gameOverBtn)):
                    pygame.quit()
                    pygame.QUIT
                            
            if event.type == pygame.MOUSEBUTTONUP:
                gameOverBtn.clicked = False
        
        case _:
            FunnyMusic.play()
            
            polomer = 250
            konik = Image(screen, 'images/konik.jpg', 0, 0, 0.5)
            konik.Align("center", math.cos(i*.05) * polomer, math.sin(i*.05) * polomer)
            konik.Draw()
            
            wtf = Text(screen, "MAS NEKDE CHYBU V GAMESTATU", size=40)
            wtf.color = ((i * .10)%255, (i * .2)%255, i%255)
            wtf.Align("center")
            wtf.Draw()
    
    
    #iterace promene abych mohl delat neco kazdy frame
    i += 1
    
    if (i > 3600000):
        i=0
    
    #vvvvvv nesahat vvvvvvvv
    pygame.display.flip()

    clock.tick(60)
    
