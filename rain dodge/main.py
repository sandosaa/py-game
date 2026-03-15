import pygame
import time
import random
pygame.font.init()
#0,0 TOP LEFT IN SCREEN

WIDTH,HEIGHT= 1000,800 #x,y of the screen
PLAYER_WIDTH = 40 
PLAYER_HEIGHT = 60
PLAYER_VELOCITY = 5
STAR_WIDTH = 10
STAR_HEIGHT = 10
STAR_VELOCITY=2

FONT = pygame.font.SysFont("comicsans",30)

WIN = pygame.display.set_mode((WIDTH,HEIGHT)) #create the window
pygame.display.set_caption("Space Dodge") #the title of window

BG = pygame.transform.scale(pygame.image.load("space.jpg"),(WIDTH,HEIGHT))
#put the image in a suitable size for background 

def draw(player,elapsed_time,stars):
    WIN.blit(BG,(0,0))
    text_time = FONT.render(f"Time: {round(elapsed_time,1)}s",1,"white")
    WIN.blit(text_time,(10,10))
    pygame.draw.rect(WIN,(60,10,180),player)
    for star in stars:
        pygame.draw.rect(WIN,"white",star)
    pygame.display.update()
    

def main():
    run = True
    player = pygame.Rect(500-20,800-PLAYER_HEIGHT,PLAYER_WIDTH,PLAYER_HEIGHT)
    clock = pygame.time.Clock()
    start_time = time.time()
    elapsed_time = 0
    star_add_increment = 2000 
    star_count = 0 

    stars = []
    hit = False
    while run:
        star_count +=clock.tick(60)
        elapsed_time = time.time()-start_time
        if star_count > star_add_increment:
            for _ in range(3):
                star_x = random.randint(0,WIDTH-STAR_WIDTH)
                star =pygame.Rect(star_x,-STAR_HEIGHT,STAR_WIDTH,STAR_HEIGHT)
                stars.append(star)
            star_add_increment= max(200,star_add_increment-50)
            star_count = 0

        for event in pygame.event.get():
            if event.type== pygame.QUIT: #to make the window open
                                  #as long as the program runs
                run = False
                break

        keys= pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x - PLAYER_VELOCITY>=0:
            player.x -=PLAYER_VELOCITY
            if keys[pygame.K_SPACE] and player.x - 2*PLAYER_VELOCITY>=0:
                player.x -=2*PLAYER_VELOCITY

        if keys[pygame.K_RIGHT] and player.x + PLAYER_VELOCITY<= WIDTH-PLAYER_WIDTH:
            player.x +=PLAYER_VELOCITY
            if keys[pygame.K_SPACE] and player.x + 2*PLAYER_VELOCITY<= WIDTH-PLAYER_WIDTH:
                player.x +=2*PLAYER_VELOCITY

        for star in stars[:]:
            star.y += STAR_VELOCITY
            if star.y > HEIGHT:
                stars.remove(star)
            elif star.y + star.height >=player.y and star.colliderect(player):
                stars.remove(star)
                hit = True
    
        if hit:
            lost_text = FONT.render(f"You Lost! with time: {round(elapsed_time,1)}s",1,"white")
            WIN.blit(lost_text,(WIDTH/2 - lost_text.get_width()/2,HEIGHT/2 - lost_text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(4000)
            break
        draw(player,elapsed_time,stars)
    pygame.quit()




if __name__ == "__main__":
    main()