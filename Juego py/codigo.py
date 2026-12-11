# Parte 1: Importaciones, configuración y variables globales
import pygame
import random
import sys

# Inicialización
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Contra Basura")
clock = pygame.time.Clock()

# Colores y tema
COLOR_CLARO = (245, 240, 220)
COLOR_OSCURO = (30, 60, 30)
VERDE_BOTON = (34, 139, 34)
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# Estado global del juego
tema_oscuro = False
musica_activa = True
avatar_seleccionado = None
bosque_actual = 0
bosques_desbloqueados = 1
puntos = 0

# Fondos y niveles
fondos_bosques = [
    {"nombre": "Bosque las Cañadas", "imagen": "images/bosque1.png", "puntos": 0},
    {"nombre": "Bosque El Manto", "imagen": "images/bosque2.png", "puntos": 15},
    {"nombre": "Bosque Mazamitla", "imagen": "images/bosque3.png", "puntos": 30},
    {"nombre": "Nauaxcampia", "imagen": "images/bosque4.png", "puntos": 45},
    {"nombre": "El Chico", "imagen": "images/bosque5.png", "puntos": 60},
    {"nombre": "Bosque Esmeralda", "imagen": "images/bosque6.png", "puntos": 75},
    {"nombre": "Peña de Lobos", "imagen": "images/bosque7.png", "puntos": 90},
    {"nombre": "Bosque la Marquesa", "imagen": "images/bosque8.png", "puntos": 110},
    {"nombre": "Bosque de Tlalpan", "imagen": "images/bosque9.png", "puntos": 150},
    {"nombre": "Bosque de Chapultepec", "imagen": "images/bosque10.png", "puntos": 200},
]

# Avatares y botones
avatares_disponibles = ["avatar1.png", "avatar2.png", "avatar3.png"]

def cargar_imagen(ruta, tam):
    try:
        img = pygame.image.load(ruta)
        return pygame.transform.smoothscale(img, tam)
    except:
        return pygame.Surface(tam)

# Cargar iconos
icono_volver = cargar_imagen("images/volver.png", (40, 40))
icono_ajustes = cargar_imagen("images/ajustes.png", (40, 40))
icono_info = cargar_imagen("images/info.png", (40, 40))
icono_pausa = cargar_imagen("images/pausa.png", (40, 40))

# Reproducir música
pygame.mixer.init()
try:
    pygame.mixer.music.load("sounds/musica.mp3")
    pygame.mixer.music.set_volume(0.1)  # volumen bajo
    pygame.mixer.music.play(-1)
except:
    musica_activa = False

# Posiciones de botones superiores
def dibujar_botones_superiores(mostrar_volver=True, mostrar_pausa=False):
    if mostrar_volver:
        screen.blit(icono_volver, (WIDTH - 140, 10))
    screen.blit(icono_ajustes, (WIDTH - 90, 10))
    screen.blit(icono_info, (WIDTH - 40, 10))
    if mostrar_pausa:
        screen.blit(icono_pausa, (WIDTH - 190, 10)) 


def manejar_eventos_botones(event):
    global tema_oscuro, musica_activa
    if event.type == pygame.MOUSEBUTTONDOWN:
        mx, my = pygame.mouse.get_pos()
        if pygame.Rect(WIDTH - 140, 10,  40, 40).collidepoint((mx, my)):
            pantalla_inicio()
        elif pygame.Rect(WIDTH - 90, 10,  40, 40).collidepoint((mx, my)):
            ajustes()
        elif pygame.Rect(WIDTH - 40, 10,  40, 40).collidepoint((mx, my)):
            instrucciones()
        elif pygame.Rect(WIDTH - 190, 10, 40, 40).collidepoint((mx, my)):
            pausa()


# Continuaré con la siguiente parte: pantalla_inicio() y funciones auxiliares
def pantalla_inicio():
    global avatar_seleccionado
    fuente = pygame.font.SysFont(None, 48)
    fuente_avatar = pygame.font.SysFont(None, 24)
    seleccionando = True
    avatar_index = 0

    while seleccionando:
        screen.fill(COLOR_OSCURO if tema_oscuro else COLOR_CLARO)
        titulo = fuente.render("Contra Basura", True, BLANCO if tema_oscuro else NEGRO)
        screen.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 50))

        texto_avatar = fuente_avatar.render("Elige tu avatar:", True, BLANCO if tema_oscuro else NEGRO)
        screen.blit(texto_avatar, (WIDTH // 2 - texto_avatar.get_width() // 2, 130))

        for i, avatar_img in enumerate(avatares_disponibles):
            avatar = cargar_imagen("images/" + avatar_img, (60, 60))
            x = WIDTH // 2 - 100 + i * 100
            y = 160
            rect = pygame.Rect(x, y, 60, 60)
            screen.blit(avatar, rect.topleft)
            if i == avatar_index:
                pygame.draw.rect(screen, VERDE_BOTON, rect, 3)

        boton_jugar = pygame.Rect(WIDTH // 2 - 100, 260, 200, 50)
        pygame.draw.rect(screen, VERDE_BOTON, boton_jugar, border_radius=10)
        texto_boton = pygame.font.SysFont(None, 36).render("Jugar", True, BLANCO)
        screen.blit(texto_boton, (boton_jugar.centerx - texto_boton.get_width() // 2, boton_jugar.centery - 18))

        boton_bosques = pygame.Rect(WIDTH // 2 - 100, 330, 200, 40)
        pygame.draw.rect(screen, VERDE_BOTON, boton_bosques, border_radius=10)
        texto_bosques = pygame.font.SysFont(None, 28).render("Ver Bosques", True, BLANCO)
        screen.blit(texto_bosques, (boton_bosques.centerx - texto_bosques.get_width() // 2, boton_bosques.centery - 14))

        dibujar_botones_superiores(mostrar_volver=False)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            manejar_eventos_botones(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                for i in range(len(avatares_disponibles)):
                    x = WIDTH // 2 - 100 + i * 100
                    y = 160
                    if pygame.Rect(x, y, 60, 60).collidepoint((mx, my)):
                        avatar_index = i
                if boton_jugar.collidepoint((mx, my)):
                    avatar_seleccionado = avatares_disponibles[avatar_index]
                    pantalla_juego()
                    return
                elif boton_bosques.collidepoint((mx, my)):
                    pantalla_bosques()

        pygame.display.flip()
        clock.tick(30)


def pantalla_bosques():
    fuente = pygame.font.SysFont(None, 32)
    corriendo = True
    while corriendo:
        screen.fill(COLOR_OSCURO if tema_oscuro else COLOR_CLARO)
        titulo = fuente.render("Bosques Desbloqueados", True, BLANCO if tema_oscuro else NEGRO)
        screen.blit(titulo, (WIDTH // 2 - titulo.get_width() // 2, 30))

        for i in range(bosques_desbloqueados):
            bosque = fondos_bosques[i]
            imagen = cargar_imagen(bosque["imagen"], (120, 90))
            x = 100 + (i % 5) * 140
            y = 100 + (i // 5) * 140
            screen.blit(imagen, (x, y))
            pygame.draw.rect(screen, VERDE_BOTON, (x, y, 120, 90), 3)

        dibujar_botones_superiores()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            manejar_eventos_botones(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                corriendo = False

        pygame.display.flip()
        clock.tick(30)


def pantalla_juego():
    global puntos, bosque_actual, bosques_desbloqueados
    corriendo = True
    fuente = pygame.font.SysFont(None, 32)

    avatar = cargar_imagen("images/" + avatar_seleccionado, (60, 60))
    disparo_img = cargar_imagen("images/disparo.png", (10, 20))
    basura_img = cargar_imagen("images/basura.png", (40, 40))
    planta_img = cargar_imagen("images/planta.png", (30, 30))
    fondo_img = cargar_imagen(fondos_bosques[bosque_actual]["imagen"], (WIDTH, HEIGHT))

    avatar_rect = avatar.get_rect(center=(WIDTH // 2, HEIGHT - 60))
    basura = []
    plantas = []
    disparos = []

    mover_izquierda = False
    mover_derecha = False
    velocidad_avatar = 7  # Puedes ajustar esta velocidad

    while corriendo:
        screen.blit(fondo_img, (0, 0))
        screen.blit(avatar, avatar_rect.topleft)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            manejar_eventos_botones(event)

            if event.type == pygame.MOUSEMOTION:
                avatar_rect.centerx = event.pos[0]

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    disparos.append(pygame.Rect(avatar_rect.centerx, avatar_rect.top, 10, 20))
                if event.key == pygame.K_LEFT:
                    mover_izquierda = True
                if event.key == pygame.K_RIGHT:
                    mover_derecha = True

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    mover_izquierda = False
                if event.key == pygame.K_RIGHT:
                    mover_derecha = False

        # Mover avatar con teclas
        if mover_izquierda:
            avatar_rect.x -= velocidad_avatar
        if mover_derecha:
            avatar_rect.x += velocidad_avatar

        # Limitar avatar a la pantalla
        if avatar_rect.left < 0:
            avatar_rect.left = 0
        if avatar_rect.right > WIDTH:
            avatar_rect.right = WIDTH

        if random.randint(0, 60) == 0:
            basura.append(pygame.Rect(random.randint(0, WIDTH - 40), 0, 40, 40))
        if random.randint(0, 100) == 0:
            plantas.append(pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30))

        for b in basura[:]:
            b.y += 5
            screen.blit(basura_img, b.topleft)
            if b.colliderect(avatar_rect):
                pantalla_derrota()
                return
            for d in disparos:
                if b.colliderect(d):
                    basura.remove(b)
                    disparos.remove(d)
                    break

        for p in plantas[:]:
            p.y += 3
            screen.blit(planta_img, p.topleft)
            if p.colliderect(avatar_rect):
                plantas.remove(p)
                puntos += 1
                if bosques_desbloqueados < len(fondos_bosques):
                    if puntos >= fondos_bosques[bosques_desbloqueados]["puntos"]:
                        bosques_desbloqueados += 1
                        bosque_actual += 1
                        fondo_img = cargar_imagen(fondos_bosques[bosque_actual]["imagen"], (WIDTH, HEIGHT))

        for d in disparos[:]:
            d.y -= 7
            screen.blit(disparo_img, d.topleft)
            if d.bottom < 0:
                disparos.remove(d)

        info_rect = pygame.Rect(10, 10, 280, 100)
        pygame.draw.rect(screen, (255, 255, 255, 180), info_rect)
        pygame.draw.rect(screen, VERDE_BOTON, info_rect, 2)

        fuente_info = pygame.font.SysFont(None, 28)
        screen.blit(fuente_info.render("Puntos: " + str(puntos), True, NEGRO), (20, 20))
        screen.blit(fuente_info.render("Nivel: " + str(bosque_actual + 1), True, NEGRO), (20, 50))

        if bosques_desbloqueados < len(fondos_bosques):
            falta = max(0, fondos_bosques[bosques_desbloqueados]["puntos"] - puntos)
            texto = "Para nivel " + str(bosques_desbloqueados + 1) + ": " + str(falta)
            screen.blit(fuente_info.render(texto, True, NEGRO), (20, 80))

        dibujar_botones_superiores(mostrar_pausa=True)
        pygame.display.flip()
        clock.tick(60)

# Pantalla de derrota
def pantalla_derrota():
    fuente = pygame.font.SysFont(None, 48)
    while True:
        screen.fill((150, 0, 0))
        mensaje = fuente.render("¡Perdiste!", True, BLANCO)
        screen.blit(mensaje, (WIDTH // 2 - mensaje.get_width() // 2, HEIGHT // 3))

        boton_menu = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2, 200, 50)
        pygame.draw.rect(screen, VERDE_BOTON, boton_menu, border_radius=10)
        texto_menu = pygame.font.SysFont(None, 32).render("Volver al Menú", True, BLANCO)
        screen.blit(texto_menu, (boton_menu.centerx - texto_menu.get_width() // 2, boton_menu.centery - 16))

        boton_reiniciar = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 70, 200, 50)
        pygame.draw.rect(screen, VERDE_BOTON, boton_reiniciar, border_radius=10)
        texto_reiniciar = pygame.font.SysFont(None, 32).render("Jugar de nuevo", True, BLANCO)
        screen.blit(texto_reiniciar, (boton_reiniciar.centerx - texto_reiniciar.get_width() // 2, boton_reiniciar.centery - 16))

        dibujar_botones_superiores()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            manejar_eventos_botones(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if boton_menu.collidepoint(event.pos):
                    pantalla_inicio()
                    return
                if boton_reiniciar.collidepoint(event.pos):
                    pantalla_juego()
                    return

        pygame.display.flip()
        clock.tick(30)

# Ajustes
def ajustes():
    global tema_oscuro, musica_activa
    fuente = pygame.font.SysFont(None, 36)
    opciones = ["Modo: Claro" if not tema_oscuro else "Modo: Oscuro",
                "Sonido: Activado" if musica_activa else "Sonido: Desactivado"]
    while True:
        screen.fill(COLOR_OSCURO if tema_oscuro else COLOR_CLARO)
        for i, texto in enumerate(opciones):
            render = fuente.render(texto, True, BLANCO if tema_oscuro else NEGRO)
            screen.blit(render, (WIDTH // 2 - render.get_width() // 2, 150 + i * 60))

        dibujar_botones_superiores()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            manejar_eventos_botones(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if 150 <= my <= 190:
                    tema_oscuro = not tema_oscuro
                    opciones[0] = "Modo: Claro" if not tema_oscuro else "Modo: Oscuro"
                elif 210 <= my <= 250:
                    musica_activa = not musica_activa
                    opciones[1] = "Sonido: Activado" if musica_activa else "Sonido: Desactivado"
                    if musica_activa:
                        try:
                            pygame.mixer.music.play(-1)
                        except:
                            pass
                    else:
                        pygame.mixer.music.stop()

        pygame.display.flip()
        clock.tick(30)

# Instrucciones
def instrucciones():
    fuente = pygame.font.SysFont(None, 28)
    textos = [
        "Objetivo: Evita la basura y recoge plantas para ganar puntos.",
        "Dispara con barra espaciadora para destruir basura.",
        "Desbloquea bosques al subir de nivel.",
        "Si chocas con basura, pierdes.",
        "Puedes cambiar el tema y la música desde ajustes."
    ]
    while True:
        screen.fill(COLOR_OSCURO if tema_oscuro else COLOR_CLARO)
        for i, linea in enumerate(textos):
            render = fuente.render(linea, True, BLANCO if tema_oscuro else NEGRO)
            screen.blit(render, (50, 100 + i * 40))

        dibujar_botones_superiores()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            manejar_eventos_botones(event)
            if event.type == pygame.MOUSEBUTTONDOWN:
                return

        pygame.display.flip()
        clock.tick(30)

def pausa():
    fuente = pygame.font.SysFont(None, 40)
    opciones = ["Reanudar", "Volver al Menú", "Salir del juego"]
    seleccion = 0
    botones = []

    while True:
        screen.fill((50, 50, 50))
        texto = fuente.render("Juego en pausa", True, BLANCO)
        screen.blit(texto, (WIDTH // 2 - texto.get_width() // 2, 100))

        botones.clear()
        for i, opcion in enumerate(opciones):
            color = VERDE_BOTON if i == seleccion else BLANCO
            rect = pygame.Rect(WIDTH // 2 - 120, 180 + i * 70, 240, 50)
            botones.append(rect)
            pygame.draw.rect(screen, color, rect, border_radius=8)
            txt = fuente.render(opcion, True, NEGRO)
            screen.blit(txt, (rect.centerx - txt.get_width() // 2, rect.centery - 20))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    seleccion = (seleccion - 1) % len(opciones)
                elif event.key == pygame.K_DOWN:
                    seleccion = (seleccion + 1) % len(opciones)
                elif event.key == pygame.K_RETURN:
                    if seleccion == 0:
                        return
                    elif seleccion == 1:
                        pantalla_inicio()
                        return
                    elif seleccion == 2:
                        pygame.quit()
                        sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                for i, rect in enumerate(botones):
                    if rect.collidepoint((mx, my)):
                        if i == 0:
                            return
                        elif i == 1:
                            pantalla_inicio()
                            return
                        elif i == 2:
                            pygame.quit()
                            sys.exit()

# Iniciar el juego
pantalla_inicio()