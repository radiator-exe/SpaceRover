# Example file showing a circle moving on screen
import pygame
from objects import *

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
priority_1 = 1
priority_2 = 1
alien = Player(pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2))
rover = Rover(pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2))
def keyboard_manager():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                priority_1 = 0
            if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                priority_1 = 1
            if event.key == pygame.K_w or event.key == pygame.K_UP:
                priority_2 = 1
            if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                priority_2 = 0

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                priority_1 = 1
            if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                priority_1 = 0
            if event.key == pygame.K_w or event.key == pygame.K_UP:
                priority_2 = 0
            if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                priority_2 = 1

    keys = pygame.key.get_pressed() 
    #if more than one key is held down, speed is halved
    if sum(keys) > 0:
        print("Hello")
        speed = 150
    else:
        speed = 300

    if keys[pygame.K_w] and priority_2 !=0:
        alien.pos.y -= speed * dt
    if keys[pygame.K_s] and priority_2 != 1:
        alien.pos.y += speed * dt
    if keys[pygame.K_a] and priority_1 != 1:
        alien.pos.x -= speed * dt
    if keys[pygame.K_d] and priority_1 != 0:
        alien.pos.x += speed * dt

def update():
    global priority_1, priority_2,running
    pygame.draw.circle(screen, "black", alien.pos, 20)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                priority_1 = 0
            if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                priority_1 = 1
            if event.key == pygame.K_w or event.key == pygame.K_UP:
                priority_2 = 1
            if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                priority_2 = 0

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a or event.key == pygame.K_LEFT:
                priority_1 = 1
            if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                priority_1 = 0
            if event.key == pygame.K_w or event.key == pygame.K_UP:
                priority_2 = 0
            if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                priority_2 = 1

    keys = pygame.key.get_pressed() 
    #if more than one key is held down, speed is halved
    if sum(keys) > 0:
        print("Hello")
        speed = 150
    else:
        speed = 300

    if keys[pygame.K_w] and priority_2 !=0:
        alien.pos.y -= speed * dt
    if keys[pygame.K_s] and priority_2 != 1:
        alien.pos.y += speed * dt
    if keys[pygame.K_a] and priority_1 != 1:
        alien.pos.x -= speed * dt
    if keys[pygame.K_d] and priority_1 != 0:
        alien.pos.x += speed * dt


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")
    #calls the subprogram to handle movement
    update()
    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
