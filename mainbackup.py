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

clock = pygame.time.Clock()

def desenhar_rabo(rabo):
    for segmento in rabo:
        pygame.draw.rect(JANELA, "green",segmento)

def criar_fruta(posicao_x,posicao_y):
    fruta = pygame.Rect((posicao_x*TAMANHO,posicao_y*TAMANHO),(TAMANHO,TAMANHO))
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
        parte_do_rabo = pygame.Rect(cabeca.topleft,(TAMANHO,TAMANHO))

    else:
        pedaco_do_rabo = rabo[0]
        parte_do_rabo = pygame.Rect(pedaco_do_rabo.topleft,(TAMANHO,TAMANHO))
        
    rabo.append(parte_do_rabo)
    return rabo

def mover_cabeca(cabeca,direcao,rabo): 
    ultima_posicao = (cabeca.x,cabeca.y)

    if direcao == "direita":
        cabeca.x += TAMANHO

    if direcao == "esquerda":
        cabeca.x -= TAMANHO

    if direcao == "cima":
        cabeca.y -= TAMANHO

    if direcao == "baixo":
        cabeca.y += TAMANHO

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

def andar(tecla,cabeca,rabo,contador_loop,velocidade,direcao_verdadeira,direcao):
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
        mover_cabeca(cabeca,direcao,rabo)
        direcao_verdadeira = direcao
        posicao_invalida = parede(cabeca)

    return direcao_verdadeira,direcao,posicao_invalida
     
def gameover_tela() :

    texto_gameover = my_font.render('GAME OVER', False, (255, 0, 0))
    texto_jogue_novamente = my_font.render('aperte enter para jogar novamente', False, (255, 0, 0))
    text_gameover_centro = texto_gameover.get_rect(center=(ALTURA//2, LARGURA//2))
    JANELA.blit(texto_gameover, text_gameover_centro)
    JANELA.blit(texto_jogue_novamente,(150,400))

def iniciar_cobra() :
    cabeca = pygame.Rect(POSICAO_INICIAL,(TAMANHO,TAMANHO))
    rabo = []
    acresentar_rabo(rabo,cabeca)
    acresentar_rabo(rabo,cabeca)
    mover_cabeca(cabeca,"direita",rabo)
    mover_cabeca(cabeca,"direita",rabo)
    direcao = None
    direcao_verdadeira = direcao

    return cabeca,rabo,direcao,direcao_verdadeira

def criar_tela_inicial():
    texto_gameover = my_font.render('INICIAR JOGO APERTE', False, (255, 0, 0))
    texto_jogue_novamente = my_font.render('APERTE ENTER PARA COMEÇAR', False, (255, 0, 0))
    text_gameover_centro = texto_gameover.get_rect(center=(ALTURA//2, LARGURA//2))
    JANELA.blit(texto_gameover, text_gameover_centro)
    JANELA.blit(texto_jogue_novamente,(150,400))

def main():
    
    pygame.display.set_caption("primeiro jogo!")

    cabeca,rabo,direcao,direcao_verdadeira = iniciar_cobra()
    direcao_verdadeira = "direita"
    fruta = criar_fruta(10,10)

    rodar = True
    contador_loop = 0
    velocidade = 20

    posicao_invalida = False
    tela_inicial = True

    tem_fruta = False

    while rodar:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                rodar = False
                pygame.quit()


            
        tecla = pygame.key.get_pressed()
    
        JANELA.fill("black")
        if tela_inicial:
            criar_tela_inicial()
            if tecla[pygame.K_RETURN]:
                tela_inicial = False 

        if posicao_invalida:
            gameover_tela()
            
            if tecla[pygame.K_RETURN]:
                posicao_invalida = False
                cabeca,rabo,direcao,direcao_verdadeira = iniciar_cobra()
                direcao_verdadeira = "direita"

                if tem_fruta == False:
                    fruta = criar_fruta(10,10)
                    tem_fruta = True 

        else:
            direcao_verdadeira,direcao,posicao_invalida = andar(tecla,cabeca,rabo,contador_loop,velocidade,direcao_verdadeira,direcao)  
            desenhar_rabo(rabo)
            pygame.draw.rect(JANELA, "blue", cabeca)
            pygame.draw.rect(JANELA, "red", fruta)
            encostou_na_fruta = cabeca.colliderect(fruta)
            if encostou_na_fruta:
                fruta = mexer_fruta(fruta,rabo)
                acresentar_rabo(rabo,cabeca)
            encostou_rabo = cabeca.collideobjects(rabo)
            
            if encostou_rabo:
                posicao_invalida = True                

       
        pygame.display.flip()
        clock.tick(FPS)
        if contador_loop == velocidade:
            contador_loop = 0
        contador_loop += 1
        
    
        
main()


if __name__ == "__main__":
    main()

# criar menu inicial 