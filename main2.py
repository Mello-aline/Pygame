import pygame
import os

#Inicializando o Pygame
pygame.init()

#Definindo tamanho da janela
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Janela com imagem")

#Definindo a cor de fundo 
BG_COLOR = (30,30,40) #Cor de fundo (cor escuro)

#Carregar imagem 
image_file = "caveira.jpg" #coloque o nome da sua imagem
if os.path.exists(image_file):
        img = pygame.image.load(image_file).convert_alpha() #Carregar Imagem 
        img_rect = img.get_rect(center=(WIDTH // 2, HEIGHT // 2)) #Centralizar a imagem 
else:
        print("imagem não encontrada")

#Loop principal do jogo
running = True
white runnin:
for event in pygame.event.get():
       if event.type == pygame.QUIT:
             runnig = False

#Preencher o fundo 
screen.fill(BG_COLOR)

#Desenhar a imagem na tela  
screen.blit(img. img_rect.topleft)

#Atualizar a tela 
pygame.display.flip()

#Finalizar o pygame
pygame.quit()
