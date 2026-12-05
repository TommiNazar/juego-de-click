import pygame
import random
import time # Importamos el módulo de tiempo que pide el PDF en la Lección 4

# ==========================================
# 1. INICIALIZACIÓN Y CONFIGURACIÓN
# ==========================================
pygame.init()

# Definimos los colores (Paleta RGB)
back = (200, 255, 255) # Celeste claro (Fondo)
YELLOW = (255, 255, 0) # Amarillo (Tarjetas)
DARK_BLUE = (80, 80, 255) # Azul oscuro (Bordes y textos)
GREEN = (0, 255, 51) # Verde (Acierto)
RED = (255, 0, 0) # Rojo (Error)
LIGHT_RED = (250, 128, 114) # Rojo claro (Fondo Derrota)
LIGHT_GREEN = (0, 255, 100) # Verde claro (Fondo Victoria)

# Crear la ventana del juego de 500x500 (M5L3 Pág 28)
mw = pygame.display.set_mode((500, 500))
mw.fill(back)

# Crear el temporizador del juego para controlar los FPS (M5L3 Pág 35)
clock = pygame.time.Clock()


# ==========================================
# 2. CREACIÓN DE CLASES (POO)
# ==========================================
# Clase Area: Crea un rectángulo base (M5L3 Pág 51)
class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        # pygame.Rect guarda las coordenadas y el tamaño
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color

    def color(self, new_color):
        # Cambia el color del rectángulo
        self.fill_color = new_color

    def fill(self):
        # Dibuja el rectángulo en la pantalla
        pygame.draw.rect(mw, self.fill_color, self.rect)

    def outline(self, frame_color, thickness):
        # Dibuja solo el borde del rectángulo
        pygame.draw.rect(mw, frame_color, self.rect, thickness)

    # Método clave para detectar si el mouse hizo clic dentro (M5L4 Pág 38)
    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)

# Clase Label: Hereda de Area y añade texto (M5L3 Pág 58)
class Label(Area):
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        # super() llama al constructor de la clase Area
        super().__init__(x, y, width, height, color)
        self.image = None # Aquí guardaremos el texto renderizado

    def set_text(self, text, fsize=30, text_color=(0, 0, 0)):
        # Prepara el texto con la fuente Verdana (M5L3 Pág 61)
        self.image = pygame.font.SysFont('verdana', fsize).render(text, True, text_color)

    def draw(self, shift_x=0, shift_y=0):
        # Dibuja el rectángulo primero
        self.fill()
        # Si hay texto configurado, lo dibuja encima con un pequeño desplazamiento
        if self.image is not None:
            mw.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))


# ==========================================
# 3. CREANDO EL JUEGO (Tarjetas y Contadores)
# ==========================================
# Lista para guardar las 4 tarjetas (M5L3 Pág 68)
cards = []
num_cards = 4
x = 70
y = 170

for i in range(num_cards):
    # Creamos una tarjeta amarilla de 70x100 píxeles
    card = Label(x, y, 70, 100, YELLOW)
    cards.append(card)
    x += 100 # Movemos la siguiente tarjeta 100 píxeles a la derecha

# --- CONTADORES (M5L4 Pág 49 y 53) ---
# Contador de Tiempo (Etiqueta fija + Etiqueta dinámica)
time_text = Label(20, 20, 100, 50, back)
time_text.set_text("Time:", 30, DARK_BLUE)
timer = Label(50, 55, 50, 40, back)

# Contador de Puntos
points_text = Label(330, 20, 150, 50, back)
points_text.set_text("Points:", 30, DARK_BLUE)
points_lbl = Label(380, 55, 50, 40, back)


# ==========================================
# 4. VARIABLES DEL JUEGO
# ==========================================
points = 0
start_time = time.time() # Registramos el tiempo de inicio (M5L4 Pág 15)
cur_time = start_time

wait = 0 # Contador de fotogramas para mostrar el CLICK (M5L3 Pág 79)
click = random.randint(1, num_cards) # Tarjeta aleatoria donde aparecerá CLICK

# Variables para el efecto de color (verde/rojo) al hacer clic
feedback_card = -1
feedback_color = YELLOW

# ==========================================
# 5. CICLO PRINCIPAL DEL JUEGO
# ==========================================
running = True
while running:
    # Obtenemos el tiempo actual en cada fotograma
    new_time = time.time()

    # --- A. MANEJO DE EVENTOS (M5L4 Pág 34) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        # Si se presiona el botón izquierdo del mouse (event.button == 1)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x_click, y_click = event.pos # Obtenemos coordenadas del clic
            
            # Revisamos si el clic cayó en alguna tarjeta
            for i in range(num_cards):
                if cards[i].collidepoint(x_click, y_click):
                    feedback_card = i # Guardamos qué tarjeta se tocó
                    
                    # Si la tarjeta tocada es la que tiene el CLICK
                    if i + 1 == click:
                        feedback_color = GREEN
                        points += 1
                    else:
                        # Si se equivocó de tarjeta, se resta un punto (M5L4 Pág 55)
                        feedback_color = RED
                        points -= 1
                    
                    # Actualizamos el texto del contador de puntos
                    points_lbl.set_text(str(points), 40, DARK_BLUE)

    # --- B. LÓGICA DE TIEMPO (M5L4 Pág 54) ---
    # Actualizamos el reloj solo si ha pasado 1 segundo completo
    if new_time - cur_time >= 1:
        timer.set_text(str(int(new_time - start_time)), 40, DARK_BLUE)
        cur_time = new_time

    # --- C. CONDICIONES DE VICTORIA Y DERROTA (M5L4 Pág 65) ---
    # Si pasaron 11 o más segundos, pierde
    if new_time - start_time >= 11:
        win = Label(0, 0, 500, 500, LIGHT_RED)
        win.set_text("¡¡Se acabó el tiempo!!", 60, DARK_BLUE)
        win.draw(110, 180)
        pygame.display.update() # Mostrar el mensaje final
        time.sleep(2) # Pausa de 2 segundos para que el jugador lea
        running = False # Sale del ciclo
        
    # Si obtuvo 5 o más puntos, gana
    if points >= 5:
        win = Label(0, 0, 500, 500, LIGHT_GREEN)
        win.set_text("¡¡¡Ganaste!!!", 60, DARK_BLUE)
        win.draw(140, 180)
        
        # Mostrar el tiempo que tardó (M5L4 Pág 65)
        resul_time = Label(90, 230, 250, 250, LIGHT_GREEN)
        resul_time.set_text("Tiempo de finalización: " + str(int(new_time - start_time)) + " sec", 30, DARK_BLUE)
        resul_time.draw(0, 0)
        
        pygame.display.update()
        time.sleep(2)
        running = False

    if not running:
        break

    # --- D. DIBUJADO EN PANTALLA ---
    mw.fill(back) # Limpiar pantalla con el fondo celeste

    # Dibujar los textos de los contadores
    time_text.draw()
    timer.draw()
    points_text.draw()
    points_lbl.draw()

    # Lógica para mostrar las tarjetas (M5L3 Pág 80)
    if wait == 0:
        wait = 20 # Reiniciar el temporizador de frames
        click = random.randint(1, num_cards) # Elegir nueva tarjeta aleatoria
        for i in range(num_cards):
            cards[i].color(YELLOW) # Todas vuelven a ser amarillas
            
            # Si es la tarjeta elegida, le ponemos el texto CLICK
            if (i + 1) == click:
                cards[i].set_text("CLICK", 30, DARK_BLUE)
                cards[i].draw(10, 40) 
            else:
                cards[i].fill() # Solo dibuja el cuadro vacío
            cards[i].outline(DARK_BLUE, 4) # Borde azul
    else:
        wait -= 1 # Ir descontando frames
        for i in range(num_cards):
            # Comprobar si esta tarjeta recibió un clic para pintarla de verde/rojo
            if i == feedback_card:
                cards[i].color(feedback_color)
                feedback_card = -1 # Se resetea para que dure solo 1 frame
            else:
                cards[i].color(YELLOW) # Color por defecto

            # Dibujar tarjetas (con o sin texto)
            if (i + 1) == click:
                cards[i].set_text("CLICK", 30, DARK_BLUE)
                cards[i].draw(10, 40)
            else:
                cards[i].fill()
            cards[i].outline(DARK_BLUE, 4)

    # Actualizar la pantalla y controlar los FPS
    pygame.display.update()
    clock.tick(40)

# Cerrar Pygame al terminar
pygame.quit()