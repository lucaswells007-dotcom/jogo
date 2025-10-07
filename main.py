import pygame
import pygame_menu
from auxiliar.tela_do_jogo import iniciar_jogo

pygame.init()

surface = pygame.display.set_mode((750, 750))
pygame.display.set_caption("Pygame-Menu Example")

settings = {
    "speed": "Normal",
    "parede":True,
    "rabo":True 
}    

def set_rabo(value, rabo):
    settings["rabo"] = rabo 

def set_speed(value, speed):
    settings["speed"] = speed

def set_parede(value, parede):
    settings["parede"]= parede

menu_principal = pygame_menu.Menu('My Game', 700, 700, theme=pygame_menu.themes.THEME_DARK)
menu_principal.add.button('Play', iniciar_jogo, settings = settings,accept_kwargs=True)

menu_config = pygame_menu.Menu('configuraçoes', 700, 700, theme=pygame_menu.themes.THEME_DARK)

menu_config.add.selector(
    'Game Speed :', 
    [('1', 50), ("2", 45), ('3', 40), ('4', 35), ('5', 30),('6', 25), ("7", 20), ('8', 15), ('9', 10), ('10', 5)],
    default=2,
    onchange=set_speed
)

menu_config.add.selector("parede",[("on", True), ("off",False)],default=0,onchange=set_parede)
menu_config.add.selector("rabo",[("on", True), ("off",False)],default=0,onchange=set_rabo)
menu_config.add.button('Voltar', pygame_menu.events.BACK)

menu_principal.add.button('configuraçoes',menu_config)
menu_principal.add.button('Quit', pygame_menu.events.EXIT)

# --- Main loop ---
while True:
    surface.fill((40, 40, 60))

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()

    if menu_principal.is_enabled():
        menu_principal.update(events)
        menu_principal.draw(surface)

    pygame.display.update()
    
    #tela de gamover 
    #logica das bombas 
    