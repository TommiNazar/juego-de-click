import pygame


pygame.init()


back = (0, 255, 0) 
mw = pygame.display.set_mode((500, 500))
mw.fill(back)

# 3. Crear un temporizador de juego
clock = pygame.time.Clock()

# 4. Ciclo del juego
running = True
while running:
    
    # Manejo de eventos (para poder cerrar la ventana)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Actualizar la escena
    # (Aquí luego pondremos el código de las tarjetas)
    
    # Actualizar la pantalla para mostrar los cambios
    pygame.display.update()
    
    # Tasa de actualización ~40 FPS
    clock.tick(40)

# Cerrar el juego correctamente al salir del ciclo
pygame.quit()