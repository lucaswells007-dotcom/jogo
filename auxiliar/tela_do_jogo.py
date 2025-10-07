import pygame
import random 

pygame.font.init() 
my_font = pygame.font.SysFont('Comic Sans MS', 30)

TAMANHO = 50
GRID_X = 15
GRID_Y = 15
LARGURA, ALTURA = GRID_X*TAMANHO, GRID_Y*TAMANHO
POSICAO_INICIAL = (TAMANHO*4,TAMANHO*4)
JANELA = pygame.display.set_mode((LARGURA, ALTURA))
FPS = 100
img_fruta_original = pygame.image.load("assets/apple.png").convert_alpha()  # keeps transparency
img_fruta = pygame.transform.scale(img_fruta_original, (TAMANHO,TAMANHO))

bg_orig = pygame.image.load("assets/fundo grama.jpg").convert()   # .convert() is fastest for opaque images
bg = pygame.transform.smoothscale(bg_orig, JANELA.get_size())    # fit to window


clock = pygame.time.Clock()


velocidade_para_level_mapping = {
    50:"1",
    45:"2",
    40:"3",
    35:"4",
    30:"5",
    25:"6",
    20:"7",
    15:"8",
    10:"9",
    5:"10"
}

def iniciar_jogo(settings=None):
    pygame.display.set_caption("primeiro jogo!")
    parede_set = settings["parede"]
    cabeca,rabo,direcao,direcao_verdadeira = iniciar_cobra(parede_set)
    direcao_verdadeira = "direita"
    fruta = criar_fruta(10,10)

    rodar = True
    contador_loop = 0
    if settings["speed"]:
        velocidade = settings["speed"]
    else:
        velocidade = 40

    set_rabo = settings["rabo"]
       
    posicao_invalida = False

    pontuacao = 0 

    while rodar:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                rodar = False
                pygame.quit()


            
        tecla = pygame.key.get_pressed()

        JANELA.blit(bg, (0, 0))

        nivel = velocidade_para_level_mapping.get(velocidade,"n/a")

        if posicao_invalida:
            gameover_tela()
            
            if tecla[pygame.K_RETURN]:
                rodar = False 
               
        else:
            direcao_verdadeira,direcao,posicao_invalida = andar(tecla,cabeca,rabo,contador_loop,velocidade,direcao_verdadeira,direcao,parede_set)  
            desenhar_rabo(rabo,cabeca)
            desenhar_cabeca(direcao_verdadeira,cabeca)
            JANELA.blit(img_fruta,fruta)
            mostrar_display(pontuacao,nivel)
            encostou_na_fruta = cabeca.colliderect(fruta)
            if encostou_na_fruta:
                fruta = mexer_fruta(fruta,rabo)
                acresentar_rabo(rabo,cabeca)
                pontuacao += 1
                velocidade,contador_loop = atualizar_velocidade(pontuacao, velocidade,contador_loop)
            encostou_rabo = cabeca.collideobjects(rabo)
            
            if encostou_rabo:
                
                if set_rabo:
                    posicao_invalida = True                

       
        pygame.display.flip()
        clock.tick(FPS)
        if contador_loop >= velocidade:
            contador_loop = 0
        contador_loop += 1

def desenhar_cabeca(direcao, cabeca):
    direcao_cabeca_img = {"direita": "assets\head_right.png",
                          "esquerda":"assets\head_left.png" ,
                          "cima": "assets\head_up.png",
                          "baixo": "assets\head_down.png"
                        }
    cabeca_path = direcao_cabeca_img.get(direcao, "assets\head_right.png")

    img_cabeca_original = pygame.image.load(cabeca_path).convert_alpha()  # keeps transparency
    img_cabeca = pygame.transform.scale(img_cabeca_original, (TAMANHO,TAMANHO))

    JANELA.blit(img_cabeca,cabeca)
    return

def atualizar_velocidade(pontuacao, velocidade,contador_loop):

    if pontuacao % 10 == 0:
        if velocidade > 5 :
            velocidade -= 5
            contador_loop = velocidade
    return velocidade, contador_loop

def desenhar_rabo(rabo,cabeca):
    segmento_frente = cabeca
    for index,segmento in enumerate(rabo):
        if index +1 < len(rabo):
            segmento_traz = rabo[index+1]
            posicao_frente = segmento_frente.topleft
            posicao_atual = segmento.topleft
            posicao_traz = segmento_traz.topleft
            posicao_relativa_frente = tuple((a - b)//50 for a, b in zip(posicao_frente,posicao_atual))
            posicao_relativa_traz = tuple((a - b)//50 for a, b in zip(posicao_traz,posicao_atual))
            if index == 0 :
                if (posicao_relativa_frente == (-1,0) and posicao_relativa_traz == (1,0)) or (posicao_relativa_frente == (1,0) and posicao_relativa_traz == (-1,0)):
                    pygame.draw.rect(JANELA, "white",segmento)
                else: 
                    pygame.draw.rect(JANELA, "green",segmento)

            else:          
                pygame.draw.rect(JANELA, "green",segmento)
                segmento_frente = segmento

def retornar_img_segmento(posicao_relativa_frente, posicao_relativa_traz,segmento):
    posicao_segmento_img = {"bottomleft": "assets/body_bottomleft.png",
                          "bottomright":"assets/body_bottomright.png" ,
                          "horizontal": "assets/body_horizontal.png",
                          "topleft": "assets/body_topleft.png",
                          "topright": "assets/body_topright.png",
                          "vertical": "assets/body_vertical.png",
                        }

    if (posicao_relativa_frente == (-1,0) and posicao_relativa_traz == (1,0)) or (posicao_relativa_frente == (1,0) and posicao_relativa_traz == (-1,0)):
        direcao = "horizontal"
    
    elif (posicao_relativa_frente == (0,-1) and posicao_relativa_traz == (0,1)) or (posicao_relativa_frente == (0,1) and posicao_relativa_traz == (0,-1)):
        direcao = "vertical"

    elif (posicao_relativa_frente == (-1,0) and posicao_relativa_traz == (0,-1)) or (posicao_relativa_frente == (0,-1) and posicao_relativa_traz == (-1,0)):
        direcao = "bottomleft"

    elif (posicao_relativa_frente == (0,-1) and posicao_relativa_traz == (1,0)) or (posicao_relativa_frente == (1,0) and posicao_relativa_traz == (0,-1)):
        direcao = "bottomright"

    elif (posicao_relativa_frente == (-1,0) and posicao_relativa_traz == (0,1)) or (posicao_relativa_frente == (0,1) and posicao_relativa_traz == (-1,0)):
        direcao = "topleft"

    elif (posicao_relativa_frente == (0,1) and posicao_relativa_traz == (1,0)) or (posicao_relativa_frente == (1,0) and posicao_relativa_traz == (0,1)):
        direcao = "topright"
# continuar daqui

    cabeca_path = posicao_segmento_img.get(direcao, "assets\head_right.png")

    img_cabeca_original = pygame.image.load(cabeca_path).convert_alpha()  # keeps transparency
    img_cabeca = pygame.transform.scale(img_cabeca_original, (TAMANHO,TAMANHO))

    JANELA.blit(img_cabeca,cabeca) 

def criar_fruta(posicao_x,posicao_y):
    fruta = img_fruta.get_rect(topleft=(posicao_x*TAMANHO,posicao_y*TAMANHO))
    return fruta

def verificar_posicao_fruta (rabo):
    grid = []
    posicao_valida_fruta = []
    for linha in range(GRID_X):
        grid_linha = []
        for coluna in range(GRID_Y):
            grid_linha.append(True)
        grid.append(grid_linha)

    for segmento_rabo in rabo: 
        segmento_rabo_x = segmento_rabo.x//TAMANHO
        segmento_rabo_y = segmento_rabo.y//TAMANHO
        grid[segmento_rabo_x][segmento_rabo_y] = False

    for index_x, linha_grid in enumerate(grid):
        for index_y,item in enumerate(linha_grid):
            if item == True:
                posicao_valida = (index_x,index_y)
                posicao_valida_fruta.append(posicao_valida)
                
    return posicao_valida_fruta     

def mexer_fruta(fruta,rabo):
    posicao_valida_fruta = verificar_posicao_fruta(rabo)
    posicao_valida = random.choice(posicao_valida_fruta)
    mover_x = posicao_valida[0]
    mover_y = posicao_valida[1]
    fruta.x = mover_x*TAMANHO
    fruta.y = mover_y*TAMANHO
    return fruta 

def acresentar_rabo(rabo,cabeca):
    if len(rabo) == 0:
        left = cabeca.topleft[0] - TAMANHO
        top = cabeca.topleft[1]
        parte_do_rabo = pygame.Rect((left,top),(TAMANHO,TAMANHO))

    else:
        pedaco_do_rabo = rabo[-1]
        parte_do_rabo = pygame.Rect(pedaco_do_rabo.topleft,(TAMANHO,TAMANHO))
        
    rabo.append(parte_do_rabo)

    return rabo

def mover_cabeca(cabeca,direcao,rabo,parede_set): 
    ultima_posicao = (cabeca.x,cabeca.y)
                
    if direcao == "direita":
        cabeca.x += TAMANHO
      
    if direcao == "esquerda":
        cabeca.x -= TAMANHO

    if direcao == "cima":
        cabeca.y -= TAMANHO

    if direcao == "baixo":
        cabeca.y += TAMANHO

    if parede_set == False:
        if cabeca.top < 0 : 
            cabeca.y = ALTURA - TAMANHO

        elif cabeca.bottom >  ALTURA: 
            cabeca.y = 0

        elif cabeca.left < 0 : 
            cabeca.x = LARGURA - TAMANHO
    
        elif cabeca.right > LARGURA:
            cabeca.x = 0 
    
    for segmento in rabo :
        ultima_posicao_rabo = (segmento.x,segmento.y)
        segmento.x = ultima_posicao[0]
        segmento.y = ultima_posicao[1]
        ultima_posicao = ( ultima_posicao_rabo[0], ultima_posicao_rabo[1])

def parede(cabeca):
    posicao_invalida = False
    if cabeca.top < 0 : 
        posicao_invalida = True

    elif cabeca.bottom >  ALTURA: 
        posicao_invalida = True 

    elif cabeca.left < 0 : 
        posicao_invalida = True 

    elif cabeca.right > LARGURA: 
        posicao_invalida = True    

    return posicao_invalida

def andar(tecla,cabeca,rabo,contador_loop,velocidade,direcao_verdadeira,direcao,parede_set):
    posicao_invalida = False
    if tecla[pygame.K_RIGHT] or tecla[pygame.K_d]:
        if direcao_verdadeira == "esquerda":
            pass
        else: 
            direcao = "direita"

    if tecla[pygame.K_LEFT] or tecla[pygame.K_a]:
        if direcao_verdadeira == "direita":
            pass
        else: 
            direcao = "esquerda"    

    if tecla[pygame.K_UP] or tecla[pygame.K_w]:

        if direcao_verdadeira == "baixo":
            pass
        else: 
            direcao = "cima"    

    if tecla[pygame.K_DOWN] or tecla[pygame.K_s]:

        if direcao_verdadeira == "cima":
            pass
        else: 
            direcao = "baixo"    

    if (direcao is not None) and (contador_loop == velocidade):
        mover_cabeca(cabeca,direcao,rabo,parede_set)
        direcao_verdadeira = direcao
        if parede_set:
            posicao_invalida = parede(cabeca)
        else:
            posicao_invalida = False

    return direcao_verdadeira,direcao,posicao_invalida
     
def gameover_tela() :

    texto_gameover = my_font.render('GAME OVER', False, (255, 0, 0))
    texto_jogue_novamente = my_font.render('aperte enter para jogar novamente', False, (255, 0, 0))
    text_gameover_centro = texto_gameover.get_rect(center=(ALTURA//2, LARGURA//2))
    JANELA.blit(texto_gameover, text_gameover_centro)
    JANELA.blit(texto_jogue_novamente,(150,400))

def iniciar_cobra(parede_set) :
    cabeca = pygame.Rect(POSICAO_INICIAL,(TAMANHO,TAMANHO))
    rabo = []
    rabo = acresentar_rabo(rabo,cabeca)
    rabo = acresentar_rabo(rabo,cabeca)
    rabo = acresentar_rabo(rabo,cabeca)

    mover_cabeca(cabeca,"direita",rabo,parede_set)
    mover_cabeca(cabeca,"direita",rabo,parede_set)
    direcao = None
    direcao_verdadeira = direcao

    return cabeca,rabo,direcao,direcao_verdadeira

def mostrar_display(pontuacao,nivel) :

    texto_pontuacao = my_font.render(f'Score: {pontuacao}', False, (255, 255, 255))
    JANELA.blit(texto_pontuacao, (600,10))

    texto_nivel = my_font.render(f'Nivel: {nivel}', False, (255, 255, 255))
    JANELA.blit(texto_nivel, (610,40))