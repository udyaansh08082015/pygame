
 

import pygame
 
# Initialize Pygame
pygame.init()
 

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 500
 

display_surface = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)
 

pygame.display.set_caption(
    "Wildlife Information Display"
)
 

background_image = pygame.transform.scale(
    pygame.image.load("background.png").convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)
 

wildlife_image = pygame.transform.scale(
    pygame.image.load("tiger.png").convert_alpha(),
    (220, 220)
)
 

wildlife_rect = wildlife_image.get_rect(
    center=(
        SCREEN_WIDTH // 2,
        SCREEN_HEIGHT // 2 - 30
    )
)
 

heading_font = pygame.font.SysFont("Arial", 36)
fact_font = pygame.font.SysFont("Arial", 28)
 

heading_text = heading_font.render(
    "Wildlife Spotlight: Tiger",
    True,
    pygame.Color("white")
)
 

heading_rect = heading_text.get_rect(
    center=(SCREEN_WIDTH // 2, 45)
)
 

fact_text = fact_font.render(
    "Tigers are powerful wild cats.",
    True,
    pygame.Color("white")
)
 

fact_rect = fact_text.get_rect(
    center=(SCREEN_WIDTH // 2, 420)
)
 
 

def game_loop():
    # Create a clock to control the frame rate
    clock = pygame.time.Clock()
 
    running = True
 
    while running:
        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
 
       
        display_surface.blit(
            background_image,
            (0, 0)
        )
 
       
        display_surface.blit(
            wildlife_image,
            wildlife_rect
        )
 
        
        display_surface.blit(
            heading_text,
            heading_rect
        )
 
        display_surface.blit(
            fact_text,
            fact_rect
        )
 
        
        pygame.display.flip()
 
        
        clock.tick(30)
 
   
    pygame.quit()
 

if __name__ == "__main__":
    game_loop()
