import pygame
import sys
import os
import json
import xml.etree.ElementTree as ET

from minigame3.scripts3.art import AnimationClass
from minigame3.scripts3.art import EntityFrames
from minigame3.scripts3.art import PlayerIdleTop, PlayerIdleBottom, PlayerMoveTop, PlayerMoveBottom

pygame.init()

art = {}
art.update(EntityFrames())
art.update(PlayerMoveTop())
art.update(PlayerMoveBottom())
art.update(PlayerIdleTop())
art.update(PlayerIdleBottom())

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.dirname(__file__))
    return os.path.join(base_path, relative_path)

def get_font_BOLD(size):
    return pygame.font.Font(resource_path("font/PixeloidSans-Bold.ttf"), size)

screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE | pygame.SCALED)
tileset = pygame.image.load(resource_path("tileset/minigame_3_tileset.png")).convert_alpha()

images = {}
scale = 3
tile_size = 32

for gid in range(1, 7):
    tile = tileset.subsurface(
        ((gid - 1) * tile_size, 0, tile_size, tile_size)
    ).copy()
    images[gid] = pygame.transform.scale(tile, (tile_size * scale, tile_size * scale))

with open("minigame3/tileset/minigame_3_tileset.tsx", "r") as f:
    tsx = f.read()

map_tiles = []
hitboxes = []
root = ET.fromstring(tsx)
collisions = {}

for tile in root.findall("tile"):
    tile_id = int(tile.get("id"))
    gid = tile_id + 1
    objectgroup = tile.find("objectgroup")

    if objectgroup is None:
        continue

    collisions[gid] = []
    for obj in objectgroup.findall("object"):
        rect = pygame.Rect(
            float(obj.get("x", 0)),
            float(obj.get("y", 0)),
            float(obj.get("width", 0)),
            float(obj.get("height", 0))
        )
        collisions[gid].append(rect)

with open("minigame3/tileset/Minigame3.tmj", "r") as f:
    map_data = json.load(f)

for layer in map_data["layers"]:
    if layer["type"] != "tilelayer":
        continue
    width = layer["width"]

    for idx, gid in enumerate(layer["data"]):
        if gid == 0:
            continue


        col = idx % width
        row = idx // width
        x = col * 96
        y = row * 96

        map_tiles.append({
            "gid": gid,
            "x": x, 
            "y": y
        })

        for collision in collisions.get(gid, []):

            hitboxes.append(
                pygame.Rect(
                    x + (collision.x * scale),
                    y + (collision.y * scale),
                    collision.width * scale,
                    collision.height * scale
                )
            )

def game3():       
    global get_font_BOLD, art
    global screen
    global tsx, map_tiles, map_data, collisions, collision, hitboxes, root, images, tileset, gid
    global objectgroup, tile, tile_id, idx, col, row, width

    WIDTH, HEIGHT = screen.get_size()
    clock = pygame.time.Clock()
    dt = 0 
        
    camera_y = 0

    jumpscare_img = pygame.transform.scale(pygame.image.load(resource_path("TestData/jumpscaer.png")).convert_alpha(), (1280, 720))

    # player_sprite = pygame.transform.scale(pygame.image.load(resource_path("TestData/testcase.png")).convert_alpha(), (100, 100))
    player_x = 640
    player_y = 3000
    player_rect = pygame.Rect(player_x, player_y, 100, 100)
    player_speed = 0
    player_state = "idle_bottom"
    player_anims = {
        "idle_bottom": AnimationClass(PlayerIdleBottom(), frame_dur=1.0),
        "idle_top": AnimationClass(PlayerIdleTop(), frame_dur=1.0),

        "move_bottom": AnimationClass(PlayerMoveBottom(), frame_dur=1.0),
        "move_top": AnimationClass(PlayerMoveTop(), frame_dur=1.0)
    }
    player_anim = player_anims[player_state]


    entity_anim = AnimationClass(EntityFrames(), frame_dur=1.0)
    entity_rect = pygame.Rect(640, 4000, 100, 100)
    entity_speed = 340
    if_entity_near = False

    text = get_font_BOLD(80).render("RUN!!!", True, (255, 255, 255))

    while True:
        screen.fill("#050c36")
        dt = clock.tick(60) / 1000
        entity_anim.update(dt)

        entity_rect.y -= entity_speed * dt

        if entity_rect.y <= player_y + 350:
            if_entity_near = True
        if if_entity_near:
            player_speed = 340

        screen.blit(text, (500, 3300 - camera_y))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.VIDEORESIZE:
                WIDTH, HEIGHT = event.w, event.h
                screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)

        camera_y = player_rect.centery - HEIGHT // 2

        keys = pygame.key.get_pressed()
        moving = False
        if if_entity_near:
            if keys[pygame.K_w]:
                player_state = "move_top"
                player_rect.y -= player_speed * dt
                moving = True
            elif keys[pygame.K_s]:
                player_state = "move_bottom"
                player_rect.y += player_speed * dt
                moving = True

        if not moving:
            if player_state == "move_top":
                player_state = "idle_top"
            elif player_state == "move_bottom":
                player_state = "idle_bottom"

        if player_rect.y >= 3073 and if_entity_near:
            player_rect.y = 3073

        player_anim = player_anims[player_state]
        player_anim.update(dt)

        x_offset = 1056
        for tile in map_tiles:
            image = images[tile["gid"]]
            screen.blit(
                image, (tile["x"] - x_offset, tile["y"] - camera_y)   
            )

        screen.blit(player_anim.GetCurrentFrame(), (player_rect.x, player_rect.y - camera_y))
        # pygame.draw.rect(screen, "black", (entity_rect.x, entity_rect.y - camera_y, entity_rect.width, entity_rect.height))

        screen.blit(entity_anim.GetCurrentFrame(), (entity_rect.x, entity_rect.y - camera_y))

        if player_rect.y <= 55 and if_entity_near:
            player_speed = 0
            player_rect.y = 55
        if player_rect.colliderect(entity_rect):
            entity_speed = 0
            player_speed = 0
            screen.blit(jumpscare_img, (0, 0))
            print("Get Jumpscared BOZO")
            return False
        
        pygame.display.update()