import pygame
import cv2
import sys

# Carrega a imagem de fundo
fundo = pygame.image.load("img/fundo.jpg")
fundo = pygame.transform.scale(fundo, (1000, 1000))  # Ajusta ao tamanho da tela


# Inicializa o Pygame
pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Boneco em Vídeo")

# Carrega o vídeo com OpenCV
video = cv2.VideoCapture("video/boneco.mp4")

# Posição inicial do vídeo
posicao = (400, 300)

clock = pygame.time.Clock()

pygame.mixer.music.load("video/music.mp3")
pygame.mixer.music.play(-1)

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            video.release()
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            posicao = evento.pos

    # Lê o próximo frame do vídeo
    ret, frame = video.read()
    if not ret:
        video.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Reinicia o vídeo
        continue

    # Converte o frame para o formato do Pygame
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame = cv2.resize(frame, (200, 200))  # Redimensiona o "boneco"
    frame_surface = pygame.surfarray.make_surface(frame.swapaxes(0, 1))

    tela.fill((255, 255, 255))
    tela.blit(frame_surface, frame_surface.get_rect(center=posicao))
    pygame.display.flip()
    clock.tick(30)  # 30 FPS

