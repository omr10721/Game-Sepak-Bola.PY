#step 1: import modules
import pygame
from pygame import * #game 2D python
import math #buat ngejar karakter lain

# Initialize pygame
pygame.init()

# Font initialization
font.init()
ukuranfont = font.Font(None,50) 
ukuranfont2 = font.Font(None,30) 
warna_hijau = (0, 255, 24)
teks_menang_messi = ukuranfont.render("Weeee messi menang",True,warna_hijau)
teks_menang_ronaldo = ukuranfont.render("Weeee ronaldoo menang",True,warna_hijau)

# background music
mixer.init()
#backsound

mixer.music.load('lagu.ogg')
mixer.music.play()
mixer.music.set_volume(0.3)

#step 2: buat kelas
class karakter(sprite.Sprite):
    #karakteristik
    def __init__(self, filename, x, y, width, height, player_speed):
        # Call for the class (Sprite) constructor:
        sprite.Sprite.__init__(self)

        # every sprite must store the image property
        self.image = transform.scale(image.load(filename), (width, height))
        self.speed = player_speed
        self.gerak = None
        # every sprite must have the rect property - the rectangle it is fitted in
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    #method
    #draw karakternya ke dalam screen
    def draw(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))
    
    def nabrak(self, karakter_lain):
        return self.rect.colliderect(karakter_lain.rect)


#kelas untuk karakter dikejar (kontrol)
class pemain_kanan(karakter):
    #method untuk kontrol
    def control(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 50:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < height - self.rect.height - 50:
            self.rect.y += self.speed

class pemain_kiri(karakter):
    #method untuk kontrol
    def control(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 50:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < height - self.rect.height - 50:
            self.rect.y += self.speed
    

#step 3: buat screen 
width = 800  
height = 750

screen = display.set_mode((width, height))
display.set_caption("game sepak bola")

# Note: Make sure this file exists in your project directory
img_background = "lapangan bola.jpg"
background = transform.scale(image.load(img_background), (width, height))


ronaldo_w = 80  
ronaldo_h = 80  
ronaldo_s = 4   

# Position computer in the middle of wider screen
ronaldo_x = 725
ronaldo_y = height - 150  # Position near bottom
ronaldo = pemain_kanan("ronaldo.png", ronaldo_x, ronaldo_y, ronaldo_w, ronaldo_h, ronaldo_s)



messi_w = 80  
messi_h = 80  
messi_s = 4   

# Position computer in the middle of wider screen
messi_x = 75
messi_y = height - 150  # Position near bottom
messi = pemain_kiri("messi.png", messi_x, messi_y, messi_w, messi_h, messi_s)



bola_w = 80  
bola_h = 80  
bola_s = 4   

# Position computer in the middle of wider screen
bola_x = (width - bola_w) // 2  # Center horizontally
bola_y = height - 150  # Position near bottom
bola = karakter("bola.png", bola_x, bola_y, bola_w, bola_h, bola_s)
kec_bola_x = 4
kec_bola_y = 4

#step 5: buat permainan
fps = time.Clock() #frame per second
game_start = True
score_menang_ronaldo = 0 
score_menang_messi = 0 

while game_start:
    for e in event.get():
        #jika kita pencet tombol silang x
        if e.type == QUIT:
            game_start = False
    
    #tampilin background
    screen.blit(background, (0, 0))

    #tampilin karakter
    ronaldo.draw()
    ronaldo.control()
    messi.draw()
    messi.control()
    bola.draw()

    #pergerakan bola otomatis
    bola.rect.x += kec_bola_x  # FIX: sebelumnya pakai kec_bola_y
    bola.rect.y += kec_bola_y

    #peraturan
    #kalau sentuh dinding atas dan bawah
    if bola.rect.y < 50 or bola.rect.y > height - bola.rect.height - 50:
        kec_bola_y *= -1  # mantul
    
    #kalau bola keluar dari area gawang (tidak masuk gol) - pantul kembali
    if bola.rect.x < 50 and (bola.rect.y < 250 or bola.rect.y > 400):
        kec_bola_x *= -1  # pantul
    
    if bola.rect.x > width - bola.rect.width - 50 and (bola.rect.y < 250 or bola.rect.y > 400):
        kec_bola_x *= -1  # pantul
    
    #GOL untuk RONALDO - bola masuk gawang kiri (Messi) dengan y antara 250-400
    if bola.rect.x <= 50 and 250 <= bola.rect.y <= 400:
        score_menang_ronaldo += 1
        bola.rect.x = (width - bola_w) // 2
        bola.rect.y = (height - bola_h) // 2
        kec_bola_x = 4  # reset kecepatan
        kec_bola_y = 4
    
    #GOL untuk MESSI - bola masuk gawang kanan (Ronaldo) dengan y antara 250-400
    if bola.rect.x >= 750 and 250 <= bola.rect.y <= 400:
        score_menang_messi += 1
        bola.rect.x = (width - bola_w) // 2
        bola.rect.y = (height - bola_h) // 2
        kec_bola_x = -4  # reset kecepatan
        kec_bola_y = 4
    
    #cek kemenangan
    if score_menang_messi >= 10:
        screen.blit(teks_menang_messi, (200, 300))
        kec_bola_x = 0
        kec_bola_y = 0
        ronaldo.speed = 0
        messi.speed = 0
    
    if score_menang_ronaldo >= 10:
        screen.blit(teks_menang_ronaldo, (150, 300))
        kec_bola_x = 0
        kec_bola_y = 0
        ronaldo.speed = 0
        messi.speed = 0
    
    #collision dengan pemain
    if messi.nabrak(bola):
        kec_bola_x = abs(kec_bola_x)  
    
    if ronaldo.nabrak(bola):
        kec_bola_x = -abs(kec_bola_x) 
    
    #tampilkan score
    score_kiri_text = ukuranfont2.render("Messi: " + str(score_menang_messi), True, warna_hijau)
    score_kanan_text = ukuranfont2.render("Ronaldo: " + str(score_menang_ronaldo), True, warna_hijau)
    
    screen.blit(score_kiri_text, (20, 20))
    screen.blit(score_kanan_text, (600, 20))

    display.update()
    fps.tick(60)

pygame.quit()
