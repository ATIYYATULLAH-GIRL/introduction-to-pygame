import pygame

pygame.init()

screen_width,screen_height=500,500
display_surface=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("My First Game Screen")
bg=pygame.image.load("Spotlight.jpg")
background_image=pygame.transform.scale(bg.convert(),(screen_width,screen_height))

angela=pygame.image.load("Zari.png")
angela_image=pygame.transform.scale(angela.convert_alpha(),(300,300))
angela_rect=angela_image.get_rect(center=(screen_width//2,screen_height//2))

text=pygame.font.Font(None,36).render("Hello world",True,pygame.Color("black"))
text_rect=text.get_rect(center=(screen_width//2,screen_height//2+220))

def game_loop():
    clock=pygame.time.Clock()
    running=True
    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
        display_surface.blit(background_image,(0,0))
        display_surface.blit(angela_image,angela_rect)
        display_surface.blit(text,text_rect)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
if __name__=="__main__":
    game_loop()