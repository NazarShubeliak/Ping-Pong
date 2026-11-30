from pygame import *
import json
import socket
from threading import Thread


WIDTH = 800
HEIGHT = 600
init()
screen = display.set_mode((WIDTH, HEIGHT))
clock = time.Clock()

font_win = font.Font(None, 78)
font_main = font.Font(None, 32)

game_over = False
winner = None
you_winner = None

def connect_to_server():
    pass

my_id, game_state, buffer, client = connect_to_server()
while True:
    for e in event.get():
        if e.type == QUIT:
            exit()

    if "winner" in game_state and game_state["winner"] is not None:
        screen.fill((20, 20, 20))

        if you_winner is None:
            if game_state["winner"] == my_id:
                you_winner = True
            else:
                you_winner = False

        if you_winner:
            text="Вітаю ви перемогли"
        else:
            text="Ви програли"


