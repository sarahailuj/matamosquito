import pygame
import random 

pygame.init()

LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Mate o mosquito")

tamanho = 50
x = random.randint(0, LARGURA - tamanho)
y = -tamanho

velocidade = 5
pontos = 0
PONTOS_PARA_GANHAR = 5

fonte = pygame.font.Font(None, 36)

rodando = True
jogando = True
venceu = False
velocidade = 2
clock = pygame.time.Clock()
while rodando:
    clock.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.MOUSEBUTTONDOWN and jogando:
            mx, my = pygame.mouse.get_pos()

            if x <= mx <= x +tamanho and y <= my <=y + tamanho:
                pontos+= 1
                x = random.randint(0, LARGURA - tamanho)
                y = -tamanho
            else:
                jogando = False

    if jogando:
        y += velocidade

        if y > ALTURA:
            jogando = False
    if pontos >= PONTOS_PARA_GANHAR:
        jogando = False
        venceu = True

    tela.fill((200,230,255))

    if jogando:
        mosquito = pygame.Surface((tamanho, tamanho))
        mosquito.fill((255, 0, 0))
        tela.blit(mosquito,(x, y ))

    texto = fonte.render(f"Pontos: {pontos}", True, (0, 0, 0))
    tela.blit(texto,(10, 10))

    if not jogando:
        if venceu:
            msg = "VOCE GANHOU!"
        else:
            msg = "VOCE PERDEU!"

        mensagem = fonte.render(msg, True,(0, 0, 0))
        tela.blit(mensagem, (LARGURA // 2 - 120, ALTURA // 2))
    pygame.display.update()
pygame.quit()