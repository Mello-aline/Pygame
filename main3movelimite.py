import pygame
import os

# inicializando o pygame
pygame.init()

# definindo o tamanho da janela padrão
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Mover Imagem com Setas")

# Definindo a cor de fundo
BG_COLOR = (142, 171, 245)

# Carregar a imagem
imagem_file = "batmam.mocinho.jpg"
if os.path.exists(imagem_file):
    img = pygame.image.load(imagem_file).convert_alpha()
    img_rect = img.get_rect(center=(WIDTH // 2, HEIGHT // 2))
else:
    print("Imagem não encontrada!")

    # Velocidade de movimento
    SPEED = 1 

    # Função para centralizar a imagem conforme o tamanho da tela
    def centralize_image():
        global img_rect, WIDTH, HEIGHT
        img_rect.center = (WIDTH // 2, HEIGHT // 2)

        # Variáveis para controle de redimensionamento
        last_width, last_height = WIDTH, HEIGHT

        # Limite de movimento para que o personagem não saia da tela
        def limit_movement():
            global img_rect, WIDTH, HEIGHT
            # Limita a posição da imagem para não sair da tela
            if img_rect.left < 0:
                img_rect.left = 0 
            if img_rect.right > WIDTH:
                img_rect.right = WIDTH
            if img_rect.top < 0:
                img_rect.top = 0
            if img_rect.bottom > HEIGHT:
                img_rect.bottom = HEIGHT

        # Loop principal do jogo
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT():
                    running = False
                
            # Verifica se o tamanho da janela foi alterado
            current_width, current_height = screen.get_size()

            # Se a janela foi redimensionada, centraliza  a Imagem
            if current_width != last_width or current_height != last_height:
                WIDTH, HEIGHT = current_width, current_height
                centralize_image()
                last_width, last_height= current_width, current_height

            # Pega as teclas pressionadas
            keys = pygame.key.get_pressed()

            # Movimentação da Imagem
            if keys[pygame.K_LEFT]:
                img_rect.x -= SPEED
            if keys[pygame.K_RIGHT]:
                img_rect.x += SPEED
            if keys[pygame.K_UP]:
                img_rect.y -= SPEED
            if keys[pygame.K_DOWN]:
                img_rect.y += SPEED

            # Limita o movimento para não sair da tela
            limit_movement()

            # Preencher o fundo
            screen.fill(BG_COLOR)

            # Desenhar o imagem na tela
            screen.blit(img, img_rect.topleft)

            # Atualizar a tela
            pygame.display.flip()

        # Finalizar o pygame
        pygame.quit() 