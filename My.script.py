# Jogo de Breakout simples em Python usando Pygame
import pygame

pygame.init()

TAMANHO_TELA = (800, 600)
TELA = pygame.display.set_mode(TAMANHO_TELA)
pygame.display.set_caption("Brick Breaker - Níveis")
relogio = pygame.time.Clock()

CORES = {
    "branca": (255, 255, 255),
    "preta": (0, 0, 0),
    "azul": (0, 0, 255),
    "verde": (0, 255, 0),
    "amarela": (255, 255, 0),
}

fonte_titulo = pygame.font.Font(None, 64)
fonte = pygame.font.Font(None, 36)

nivel = 1
max_niveis = 7
pontoacao = 0
estado_jogo = "MENU"
mensagem_final = ""

bolinha = pygame.Rect(392, 480, 15, 15)
jogador = pygame.Rect(350, 550, 100, 15)
movimento_bolinha = [4, -4]
blocos = []


def criar_blocos(num_nivel):
    quantidade_blocos = 10
    quantidade_linhas = 4 + num_nivel

    largura_tela = TAMANHO_TELA[0]
    largura_bloco = (largura_tela - 20 - (quantidade_blocos - 1) * 10) // quantidade_blocos
    altura_bloco = 15

    novos_blocos = []
    for linha in range(quantidade_linhas):
        for coluna in range(quantidade_blocos):
            bloco = pygame.Rect(
                10 + coluna * (largura_bloco + 10),
                40 + linha * (altura_bloco + 10),
                largura_bloco,
                altura_bloco,
            )
            novos_blocos.append(bloco)
    return novos_blocos


def iniciar_nivel(num_nivel):
    global blocos, movimento_bolinha

    bolinha.center = (400, 480)
    jogador.x = 350
    velocidade = 3 + num_nivel
    movimento_bolinha = [velocidade, -velocidade]
    blocos = criar_blocos(num_nivel)


def desenhar_menu():
    TELA.fill(CORES["preta"])
    titulo = fonte_titulo.render("BRICK BREAKER", True, CORES["amarela"])
    instrucao = fonte.render("Pressione ESPAÇO para começar", True, CORES["branca"])
    controles = fonte.render("Use as SETAS Esquerda e Direita para mover", True, CORES["verde"])

    TELA.blit(titulo, titulo.get_rect(center=(400, 200)))
    TELA.blit(instrucao, instrucao.get_rect(center=(400, 300)))
    TELA.blit(controles, controles.get_rect(center=(400, 360)))


def desenhar_jogo():
    TELA.fill(CORES["preta"])
    pygame.draw.rect(TELA, CORES["azul"], jogador)
    pygame.draw.ellipse(TELA, CORES["branca"], bolinha)

    for bloco in blocos:
        pygame.draw.rect(TELA, CORES["verde"], bloco)

    texto_nivel = fonte.render(f"Nível: {nivel}", True, CORES["branca"])
    texto_pontos = fonte.render(f"Pontos: {pontoacao}", True, CORES["branca"])
    TELA.blit(texto_nivel, (10, 10))
    TELA.blit(texto_pontos, (680, 10))


def desenhar_fim():
    TELA.fill(CORES["preta"])
    texto_fim = fonte_titulo.render(mensagem_final, True, CORES["amarela"])
    texto_pontos = fonte.render(f"Pontuação final: {pontoacao}", True, CORES["branca"])
    reiniciar = fonte.render("Pressione R para voltar ao menu", True, CORES["verde"])

    TELA.blit(texto_fim, texto_fim.get_rect(center=(400, 250)))
    TELA.blit(texto_pontos, texto_pontos.get_rect(center=(400, 320)))
    TELA.blit(reiniciar, reiniciar.get_rect(center=(400, 380)))


def atualizar_bolinha():
    global pontoacao, estado_jogo, mensagem_final, nivel

    bolinha.x += movimento_bolinha[0]
    bolinha.y += movimento_bolinha[1]

    if bolinha.left <= 0 or bolinha.right >= TAMANHO_TELA[0]:
        movimento_bolinha[0] = -movimento_bolinha[0]
    if bolinha.top <= 0:
        movimento_bolinha[1] = -movimento_bolinha[1]

    if bolinha.bottom >= TAMANHO_TELA[1]:
        mensagem_final = "Fim de jogo! Você perdeu."
        estado_jogo = "FIM"
        return

    if bolinha.colliderect(jogador):
        movimento_bolinha[1] = -abs(movimento_bolinha[1])

    for bloco in blocos[:]:
        if bolinha.colliderect(bloco):
            blocos.remove(bloco)
            movimento_bolinha[1] = -movimento_bolinha[1]
            pontoacao += 10
            break

    if not blocos:
        if nivel < max_niveis:
            nivel += 1
            iniciar_nivel(nivel)
        else:
            mensagem_final = "PARABÉNS! VOCÊ ZEROU!"
            estado_jogo = "FIM"


iniciar_nivel(nivel)
rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if estado_jogo == "MENU" and evento.key == pygame.K_SPACE:
                nivel = 1
                pontoacao = 0
                iniciar_nivel(nivel)
                estado_jogo = "JOGANDO"

            if estado_jogo == "FIM" and evento.key == pygame.K_r:
                nivel = 1
                pontoacao = 0
                mensagem_final = ""
                iniciar_nivel(nivel)
                estado_jogo = "MENU"

    if estado_jogo == "JOGANDO":
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            jogador.x = max(0, jogador.x - 15)
        if teclas[pygame.K_RIGHT]:
            jogador.x = min(TAMANHO_TELA[0] - jogador.width, jogador.x + 15)

        atualizar_bolinha()
        desenhar_jogo()
    elif estado_jogo == "FIM":
        desenhar_fim()
    else:
        desenhar_menu()

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
