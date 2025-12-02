import pygame

# Inicia o pygame
pygame.init()

# Cria a janela
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Quadrado Móvel")

# Define cor de fundo e cor do quadrado
cor_fundo = (30, 30, 30)
cor_quadrado = (0, 200, 255)

# Tamanho e posição inicial do quadrado
largura = 50
altura = 50
x = 375  # centralizado horizontalmente
y = 275  # centralizado verticalmente
velocidade = 5

# Loop principal
rodando = True
while rodando:
    pygame.time.delay(10)  # pequena pausa pra não ficar rápido demais

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Detecta teclas pressionadas
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        x -= velocidade
    if teclas[pygame.K_RIGHT]:
        x += velocidade
    if teclas[pygame.K_UP]:
        y -= velocidade
    if teclas[pygame.K_DOWN]:
        y += velocidade

    # Atualiza a tela
    tela.fill(cor_fundo)
    pygame.draw.rect(tela, cor_quadrado, (x, y, largura, altura))
    pygame.display.update()

pygame.quit()
