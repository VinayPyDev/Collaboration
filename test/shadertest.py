import pygame
import pygame_shaders
import time

WIDTH, HEIGHT = 640, 480
pygame.init()
screen = pygame.display.set_mode(
    (WIDTH, HEIGHT),
    pygame.OPENGL | pygame.DOUBLEBUF | pygame.SCALED | pygame.RESIZABLE
)
display = pygame.Surface((WIDTH, HEIGHT))

# Single shader targeting `display` — no DefaultScreenShader
shader = pygame_shaders.Shader("vertex.glsl", "fragment.glsl", display)

start = time.time()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    display.fill((255, 255, 255))
    pygame.draw.rect(display, (255, 0, 0), (200, 200, 20, 20))

    shader.time = time.time() - start
    shader.wiggle = 3.0
    shader.smear = 0.5
    shader.render_direct(pygame.Rect(0, 0, WIDTH, HEIGHT))
    pygame.display.flip()   