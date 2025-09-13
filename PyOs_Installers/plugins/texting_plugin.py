import pygame
import time
import sys

# Inicializar pygame
pygame.init()
pygame.mixer.init()

# Configuración de la ventana
WIDTH, HEIGHT = 800, 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hola")

# Fuente
font = pygame.font.SysFont("consolas", 32)

# Colores
WHITE = (255, 255, 255)
RED = (255, 50, 50)
BLUE = (50, 150, 255)

# Sonido (necesitas un archivo tecla.wav en la misma carpeta)
try:
    sound = pygame.mixer.Sound("tecla.wav")
except:
    sound = None
    print("⚠ No se encontró 'tecla.wav'. No habrá sonido.")

# Función para escribir texto con efecto máquina de escribir
def TypeWriter(text, delay=0.05, color=WHITE, y=50, LastWait=0):
    display_text = ""
    for char in text:
        display_text += char

        # Dibujar en pantalla
        window.fill((0, 0, 0))
        rendered = font.render(display_text, True, color)
        window.blit(rendered, (50, y))
        pygame.display.flip()

        # Sonido
        if char.strip() and sound:
            sound.play()

        # Delay según signos
        if char in ".!?":
            time.sleep(delay * 8)
        elif char in ",;:":
            time.sleep(delay * 4)
        else:
            time.sleep(delay)
    
    time.sleep(LastWait)

def Died():
    TypeWriter("^-^", delay=0, color=RED, LastWait=2)
    TypeWriter("Next day im walkin' the road", delay=0.07)
    TypeWriter("Kickin' rocks, it's my fault", LastWait=0.3)
    TypeWriter("My life's the worst story told", delay=0.05, LastWait=0.1)
    TypeWriter("I'll be this way 'till i'm old", delay=0.05, LastWait=0.2)
    TypeWriter("I rip the page of the book", delay=0.07, LastWait=0.3)
    TypeWriter("I'm just so misunderstood", delay=0.07, LastWait=0.2)
    TypeWriter("I always think about her", color=RED, delay=0.07, LastWait=0.2)
    TypeWriter("And when my life felt good", delay=0.07)

def Lonely():
    TypeWriter("Lonely. Lonely.,", delay=0.05, y=50)
    TypeWriter("I guess im lonely.,", delay=0.05, y=100)
    TypeWriter("No se ke dice aca :v", delay=0.15, y=150)
    TypeWriter("Lonely. Lonely.,", delay=0.05, y=200)
    TypeWriter("I guess im lonely.,", delay=0.05, y=250)
    TypeWriter("Que no ce dije >:v,", delay=0.15, y=300)

TablaLista = {}
TablaTiempo = {}

def Lista(Numero):
    y = 50
    for i in range(Numero):
        Texto = input(f"Ingrese el texto {i+1}: ")
        Tiempo = float(input("Ingrese el tiempo (delay): "))

        TablaLista[i] = Texto
        TablaTiempo[i] = Tiempo
    
    for i in TablaLista:
        TypeWriter(TablaLista[i], delay=TablaTiempo[i], color=RED, y=y)
        y += 50
    
    TablaLista.clear()
    TablaTiempo.clear()

def Dar():
    while True:
        Texto = input("Ingresa texto vroter: ")

        if Texto.lower() == "lista":
            ValorNum = int(input("Ingresa la cantidad de la lista: "))
            Lista(ValorNum)
        elif Texto.lower() == "lonely":
            Lonely()
        elif Texto.lower() == "ded":
            Died()

        else:
            TypeWriter(Texto, delay=0.05, color=BLUE, y=50)

        # Espera un poco antes de permitir otra entrada
        time.sleep(1)

# Loop principal (pygame necesita esto)
def main():
    running = True
    pygame.display.flip()

    # El "Dar()" sigue funcionando desde consola, mientras la ventana de pygame muestra el texto
    import threading
    hilo = threading.Thread(target=Dar, daemon=True)
    hilo.start()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()
    sys.exit()

main()
