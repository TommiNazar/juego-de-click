import pygame

# ==========================================
# 1. CONFIGURACIÓN INICIAL Y ESCENA (Pág. 37)
# ==========================================
pygame.init()

# Definición de colores (Paleta RGB)
LIGHT_BLUE = (200, 255, 255) # Fondo
YELLOW = (255, 255, 0)       # Tarjetas
DARK_BLUE = (80, 80, 255)    # Borde de tarjetas
BLACK = (0, 0, 0)            # Texto

# Crear escena de 500x500 y rellenar con color
mw = pygame.display.set_mode((500, 500))
mw.fill(LIGHT_BLUE)

# Crear temporizador de juego
clock = pygame.time.Clock()


# ==========================================
# 2. CLASE AREA (Pág. 49-51)
# ==========================================
class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color

    def color(self, new_color):
        self.fill_color = new_color

    def fill(self):
        pygame.draw.rect(mw, self.fill_color, self.rect)

    def outline(self, frame_color, thickness):
        pygame.draw.rect(mw, frame_color, self.rect, thickness)


# ==========================================
# 3. CLASE LABEL (Derivada de Area) (Pág. 58-64)
# ==========================================
class Label(Area):
    def set_text(self, text, fsize=20, text_color=BLACK):
        # Crea la imagen del texto
        self.image = pygame.font.SysFont('verdana', fsize).render(text, True, text_color)

    def draw(self):
        # Primero dibuja el rectángulo
        self.fill()
        # Luego calcula el centro exacto y coloca el texto ahí
        text_rect = self.image.get_rect(center=self.rect.center)
        mw.blit(self.image, text_rect)


# ==========================================
# 4. CREAR EL CONJUNTO DE 4 TARJETAS (Pág. 68)
# ==========================================
cards = []
num_cards = 4

# Coordenadas para que queden perfectamente centradas
x = 60  
y = 190 

for i in range(num_cards):
    # Creamos la tarjeta con las nuevas medidas: 80 de ancho x 120 de alto
    card = Label(x, y, 80, 120, YELLOW)
    
    # Establecemos el texto y el tamaño de la fuente
    card.set_text('CLICK', 25) 
    
    # Añadimos la tarjeta a la lista
    cards.append(card)
    
    # Aumentamos X para la siguiente tarjeta: 80 (ancho) + 20 (distancia) = 100
    x += 100 


# ==========================================
# 5. CICLO DEL JUEGO (Pág. 34-40)
# ==========================================
running = True
while running:
    # 1. Manejo de eventos (para poder cerrar la ventana)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Volver a pintar el fondo (borra el frame anterior)
    mw.fill(LIGHT_BLUE)

    # 3. Dibujar todas las tarjetas de la lista
    for card in cards:
        card.draw()              # Dibuja el rectángulo amarillo y el texto centrado
        card.outline(DARK_BLUE, 4) # Dibuja el borde morado con grosor 4

    # 4. Actualizar la escena y establecer los FPS
    pygame.display.update()
    clock.tick(40)

# Cerrar Pygame al salir del ciclo
pygame.quit()