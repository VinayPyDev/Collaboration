import pygame
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_path, relative_path)

def load_keys():
    return {
        "key1": pygame.image.load(resource_path("data/sprite-0001.png")).convert_alpha(),
        "key2": pygame.image.load(resource_path("data/sprite-0003.png")).convert_alpha(),
        "key3": pygame.image.load(resource_path("data/sprite-0004.png")).convert_alpha(),
        "key4": pygame.image.load(resource_path("data/sprite-0005.png")).convert_alpha()
    }
def render_key1(screen, art):
    screen.blit(art["key1"], (105, 0))
def render_key2(screen, art):
    screen.blit(art["key2"], (40, 65))
def render_key3(screen, art):
    screen.blit(art["key3"], (105, 65))
def render_key4(screen, art):
    screen.blit(art["key4"], (170, 65))

def EntityFrames():
    return {
        "Entity1": pygame.transform.scale(pygame.image.load(resource_path("data/dark_entity_1(1).png")).convert_alpha(), (100, 100)),
        "Entity2": pygame.transform.scale(pygame.image.load(resource_path("data/dark_entity_2(1).png")).convert_alpha(), (100, 100)),
        "Entity3": pygame.transform.scale(pygame.image.load(resource_path("data/dark_entity_3(1).png")).convert_alpha(), (100, 100))
    }

def PlayerIdleTop():
    return {
        "IdleTop1": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_idle_3.png")).convert_alpha(), (100, 100)),
        "IdleTop2": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_idle_4.png")).convert_alpha(), (100, 100))
    }
def PlayerIdleBottom():
    return {
        "IdleBottom1": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_idle_1.png")).convert_alpha(), (100, 100)),
        "IdleBottom2": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_idle_2.png")).convert_alpha(), (100, 100))
    }

def PlayerMoveTop():
    return {
        "MoveTop1": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_walk_3.png")).convert_alpha(), (100, 100)),
        "MoveTop2": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_walk_4.png")).convert_alpha(), (100, 100))
    }
def PlayerMoveBottom():
    return {
        "MoveBottom1": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_walk_1.png")).convert_alpha(), (100, 100)),
        "MoveBottom2": pygame.transform.scale(pygame.image.load(resource_path("data/3_player_walk_2.png")).convert_alpha(), (100, 100))
    }

class AnimationClass():
    def __init__(self, image_dict, frame_dur=1.0):
        self.frames = list(image_dict.values())
        self.frame_dur = frame_dur
        self.frame_idx = 0
        self.elapsed = 0.0

    def update(self, dt):
        if not self.frames:
            return
        self.elapsed += dt
        if self.elapsed >= self.frame_dur:
            self.elapsed -= self.frame_dur
            self.frame_idx = (self.frame_idx + 1) % len(self.frames)
        
    def GetCurrentFrame(self):
        return self.frames[self.frame_idx]