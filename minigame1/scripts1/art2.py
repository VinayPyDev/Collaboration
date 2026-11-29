import pygame
import sys
import os

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_path, relative_path)

def PlayerUp():
    return {
        "Up1": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_up_1.png")).convert_alpha(), (100, 100)),
        "Up2": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_up_2.png")).convert_alpha(), (100, 100)),
        "Up3": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_up_3.png")).convert_alpha(), (100, 100))
    }

def PlayerDown():
    return {
        "Down1": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_down_1.png")).convert_alpha(), (100, 100)),
        "Down2": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_down_2.png")).convert_alpha(), (100, 100)),
        "Down3": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_down_3.png")).convert_alpha(), (100, 100))
    }

def PlayerLeft():
    return {
        "Left1": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_left_1.png")).convert_alpha(), (100, 100)),
        "Left2": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_left_2.png")).convert_alpha(), (100, 100)),
        "Left3": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_left_3.png")).convert_alpha(), (100, 100))
    }

def PlayerRight():
    return {
        "Right1": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_right_1.png")).convert_alpha(), (100, 100)),
        "Right2": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_right_2.png")).convert_alpha(), (100, 100)),
        "Right3": pygame.transform.scale(pygame.image.load(resource_path("data2/player/player_right_3.png")).convert_alpha(), (100, 100))
    }

def DogIdle():
    return {
        "DogIdle1": pygame.transform.scale(pygame.image.load(resource_path("data2/dog/dog_idle_1.png")).convert_alpha(), (85, 85)),
        "DogIdle2": pygame.transform.scale(pygame.image.load(resource_path("data2/dog/dog_idle_2.png")).convert_alpha(), (85, 85))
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

    def draw(self, surface, x, y, camera_x, camera_y, center_offset=(50, 100)):
        if not self.frames:
            return
        frame = self.GetCurrentFrame()
        sprite_rect = frame.get_rect()
        sprite_rect.center = (
            x + center_offset[0] - camera_x,
            y + center_offset[1] - camera_y,
        )
        surface.blit(frame, sprite_rect)