from pygame.math import Vector2
screen_width = 1280
screen_height = 720
tile_size = 64

overlay_position = {
    'tool' : (40,screen_height - 15),
    'seed' : (70,screen_height - 5)
}
PLAYER_TOOL_OFFSET = {
    'left' : Vector2(-50, 40),
    'right' : Vector2(50, 40),
    'up' : Vector2(0, -10),
    'down' : Vector2(0, 50)
}