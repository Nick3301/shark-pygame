import pygame
import random
import os

# ---------------- CONFIGURAÇÃO ----------------

pygame.init()

LARGURA = 600
ALTURA = 600
CELULA = 50

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Frogger Simples")

clock = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 36)

# Cores
VERDE = (0, 200, 0)
VERDE_ESCURO = (0, 120, 0)
PRETO = (20, 20, 20)
BRANCO = (255, 255, 255)
CINZENTO = (80, 80, 80)
VERMELHO = (220, 0, 0)
AMARELO = (255, 255, 0)
AZUL = (0, 100, 220)

# Ficheiro do highscore
HIGHSCORE_FILE = "frogger_highscore.txt"


# ---------------- HIGHSCORE ----------------

def carregar_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        try:
            with open(HIGHSCORE_FILE, "r") as ficheiro:
                return int(ficheiro.read())
        except:
            return 0
    return 0


def guardar_highscore(valor):
    with open(HIGHSCORE_FILE, "w") as ficheiro:
        ficheiro.write(str(valor))


highscore = carregar_highscore()


# ---------------- ESTADOS DO JOGO ----------------

MENU = 0
JOGO = 1
GAME_OVER = 2

estado = MENU


# ---------------- VARIÁVEIS DO JOGO ----------------

vidas = 3
score = 0
nivel = 1

sapo_x = LARGURA // 2
sapo_y = ALTURA - CELULA

carros = []


# ---------------- FUNÇÕES ---------------------------

def desenhar_texto(texto, cor, x, y):
    imagem = fonte.render(texto, True, cor)
    tela.blit(imagem, (x, y))


def criar_carros():
    """
    Cria os carros das várias faixas.
    Cada carro tem:
    - um retângulo
    - uma velocidade
    """

    lista_carros = []

    faixas = [
        {"y": 100, "direcao": 1, "vel": 2},
        # {"y": 150, "direcao": -1, "vel": 3},
        {"y": 200, "direcao": -1, "vel": 3},
        {"y": 300, "direcao": 1, "vel": 3},
        {"y": 400, "direcao": -1, "vel": 4},
    ]

    # A dificuldade aumenta com o nível
    velocidade_extra = nivel * 0.4

    # De 3 em 3 níveis, aparece mais um carro por faixa
    quantidade_carros = 2 + nivel // 3

    if quantidade_carros > 4:
        quantidade_carros = 4

    for faixa in faixas:
        for i in range(quantidade_carros):
            largura_carro = 80
            altura_carro = 40

            x = i * 200
            y = faixa["y"] + 5

            rect = pygame.Rect(x, y, largura_carro, altura_carro)

            velocidade = (faixa["vel"] + velocidade_extra) * faixa["direcao"]

            lista_carros.append([rect, velocidade])

    return lista_carros


def reiniciar_posicao_sapo():
    global sapo_x, sapo_y

    sapo_x = LARGURA // 2
    sapo_y = ALTURA - CELULA


def reiniciar_jogo():
    global vidas, score, nivel, carros

    vidas = 3
    score = 0
    nivel = 1

    reiniciar_posicao_sapo()

    carros = criar_carros()


# ---------------- LOOP PRINCIPAL ----------------

running = True

while running:
    clock.tick(60)

    # ---------------- EVENTOS ----------------

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            running = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                running = False

            # Menu inicial
            if estado == MENU:
                if evento.key == pygame.K_RETURN:
                    reiniciar_jogo()
                    estado = JOGO

            # Game Over
            elif estado == GAME_OVER:
                if evento.key == pygame.K_RETURN:
                    reiniciar_jogo()
                    estado = JOGO

            # Jogo ativo
            elif estado == JOGO:

                # Movimento por células
                if evento.key == pygame.K_LEFT and sapo_x > 0:
                    sapo_x -= CELULA

                if evento.key == pygame.K_RIGHT and sapo_x < LARGURA - CELULA:
                    sapo_x += CELULA

                if evento.key == pygame.K_UP and sapo_y > 0:
                    sapo_y -= CELULA

                if evento.key == pygame.K_DOWN and sapo_y < ALTURA - CELULA:
                    sapo_y += CELULA

    # ---------------- LÓGICA DO JOGO ----------------

    if estado == JOGO:

        # Mover carros
        for carro in carros:
            rect = carro[0]
            velocidade = carro[1]

            rect.x += velocidade

            # Se o carro sair pela direita, volta pela esquerda
            if rect.x > LARGURA:
                rect.x = -rect.width

            # Se o carro sair pela esquerda, volta pela direita
            if rect.x < -rect.width:
                rect.x = LARGURA

        # Retângulo do sapo
        sapo_rect = pygame.Rect(sapo_x, sapo_y, CELULA, CELULA)

        # Verificar colisão entre sapo e carros
        for carro in carros:
            rect = carro[0]

            if sapo_rect.colliderect(rect):
                vidas -= 1
                reiniciar_posicao_sapo()

                if vidas <= 0:
                    estado = GAME_OVER

                    if score > highscore:
                        highscore = score
                        guardar_highscore(highscore)

                break

        # Verificar se chegou ao topo
        if sapo_y == 0:
            score += 100
            nivel += 1

            reiniciar_posicao_sapo()

            # Recria os carros com dificuldade maior
            carros = criar_carros()

    # ---------------- DESENHO ----------------

    tela.fill(PRETO)

    if estado == MENU:
        desenhar_texto("FROGGER SIMPLES", BRANCO, 180, 220)
        desenhar_texto("ENTER - Comecar", BRANCO, 190, 270)
        desenhar_texto("ESC - Sair", BRANCO, 220, 310)
        desenhar_texto(f"Highscore: {highscore}", AMARELO, 210, 360)

    elif estado == JOGO:

        # Zonas seguras
        pygame.draw.rect(tela, VERDE_ESCURO, (0, 0, LARGURA, CELULA))
        pygame.draw.rect(tela, VERDE_ESCURO, (0, ALTURA - CELULA, LARGURA, CELULA))

        # Estrada
        pygame.draw.rect(tela, CINZENTO, (0, 100, LARGURA, 350))

        # Linhas da estrada
        for y in [150, 250, 350]:
            pygame.draw.line(tela, BRANCO, (0, y), (LARGURA, y), 2)

        # Desenhar carros
        for carro in carros:
            rect = carro[0]
            pygame.draw.rect(tela, VERMELHO, rect)

        # Desenhar sapo
        pygame.draw.rect(tela, VERDE, (sapo_x, sapo_y, CELULA, CELULA))

        # HUD
        desenhar_texto(f"Score: {score}", BRANCO, 10, 10)
        desenhar_texto(f"Vidas: {vidas}", BRANCO, 10, 40)
        desenhar_texto(f"Nivel: {nivel}", BRANCO, 10, 70)

    elif estado == GAME_OVER:
        desenhar_texto("GAME OVER", VERMELHO, 220, 220)
        desenhar_texto(f"Score final: {score}", BRANCO, 200, 270)
        desenhar_texto(f"Highscore: {highscore}", AMARELO, 205, 310)
        desenhar_texto("ENTER - Jogar novamente", BRANCO, 150, 360)
        desenhar_texto("ESC - Sair", BRANCO, 220, 400)

    pygame.display.flip()

pygame.quit()