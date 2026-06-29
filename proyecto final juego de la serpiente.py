import pygame
import random
import sys
import os

pygame.init()

ANCHO = 700
ALTO = 500
TAM = 20
ARCHIVO_PUNTAJES = "puntajes.txt"

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de la Serpiente")

NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
AMARILLO = (255, 255, 0)

reloj = pygame.time.Clock()

fuente_titulo = pygame.font.SysFont("Arial", 45)
fuente_texto = pygame.font.SysFont("Arial", 28)
fuente_info = pygame.font.SysFont("Arial", 22)
fuente_puntaje = pygame.font.SysFont("Arial", 25)


def escribir(texto_mostrar, fuente, color, x, y):
    texto_render = fuente.render(texto_mostrar, True, color)
    pantalla.blit(texto_render, (x, y))


def leer_puntajes():
    if not os.path.exists(ARCHIVO_PUNTAJES):
        return []

    puntajes = []

    with open(ARCHIVO_PUNTAJES, "r") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea.isdigit():
                puntajes.append(int(linea))

    puntajes.sort(reverse=True)
    return puntajes[:10]


def guardar_puntaje(puntaje):
    puntajes = leer_puntajes()
    puntajes.append(puntaje)
    puntajes.sort(reverse=True)
    puntajes = puntajes[:10]

    with open(ARCHIVO_PUNTAJES, "w") as archivo:
        for p in puntajes:
            archivo.write(str(p) + "\n")


def obtener_record():
    puntajes = leer_puntajes()
    if len(puntajes) == 0:
        return 0
    return puntajes[0]


def mostrar_puntaje(puntaje):
    record = obtener_record()
    escribir(f"Puntaje: {puntaje}", fuente_puntaje, VERDE, 10, 10)
    escribir(f"Récord: {record}", fuente_puntaje, AMARILLO, 10, 40)


def generar_comida(snake):
    while True:
        food = (
            random.randrange(0, ANCHO, TAM),
            random.randrange(0, ALTO, TAM)
        )
        if food not in snake:
            return food


def juego():
    snake = [(100, 100)]
    direccion = (TAM, 0)
    food = generar_comida(snake)
    puntaje = 0
    jugando = True

    while jugando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP and direccion != (0, TAM):
                    direccion = (0, -TAM)
                elif evento.key == pygame.K_DOWN and direccion != (0, -TAM):
                    direccion = (0, TAM)
                elif evento.key == pygame.K_LEFT and direccion != (TAM, 0):
                    direccion = (-TAM, 0)
                elif evento.key == pygame.K_RIGHT and direccion != (-TAM, 0):
                    direccion = (TAM, 0)
                elif evento.key == pygame.K_ESCAPE:
                    jugando = False

        cabeza = (
            snake[0][0] + direccion[0],
            snake[0][1] + direccion[1]
        )

        snake.insert(0, cabeza)

        if cabeza == food:
            puntaje += 1
            food = generar_comida(snake)
        else:
            snake.pop()

        if (
            cabeza[0] < 0 or cabeza[0] >= ANCHO or
            cabeza[1] < 0 or cabeza[1] >= ALTO or
            cabeza in snake[1:]
        ):
            guardar_puntaje(puntaje)
            game_over(puntaje)
            jugando = False

        pantalla.fill(NEGRO)

        for bloque in snake:
            pygame.draw.rect(pantalla, VERDE, (bloque[0], bloque[1], TAM, TAM))

        pygame.draw.rect(pantalla, ROJO, (food[0], food[1], TAM, TAM))

        mostrar_puntaje(puntaje)

        pygame.display.update()
        reloj.tick(10)


def game_over(puntaje):
    esperando = True
    record = obtener_record()

    while esperando:
        pantalla.fill(NEGRO)

        escribir("GAME OVER", fuente_titulo, ROJO, 220, 80)
        escribir(f"Puntaje final: {puntaje}", fuente_texto, BLANCO, 230, 150)
        escribir(f"Récord máximo: {record}", fuente_texto, AMARILLO, 220, 190)

        escribir("R - Reiniciar juego", fuente_texto, VERDE, 220, 260)
        escribir("M - Volver al menú", fuente_texto, AMARILLO, 220, 310)
        escribir("ESC - Salir", fuente_texto, BLANCO, 260, 360)

        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    juego()
                    esperando = False
                elif evento.key == pygame.K_m:
                    esperando = False
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def pantalla_mejores_puntajes():
    mostrando = True

    while mostrando:
        pantalla.fill(NEGRO)

        escribir("MEJORES PUNTAJES", fuente_titulo, AMARILLO, 150, 40)

        puntajes = leer_puntajes()

        if len(puntajes) == 0:
            escribir("Aún no hay puntajes guardados.", fuente_texto, BLANCO, 160, 180)
        else:
            y = 120
            for i, puntaje in enumerate(puntajes):
                escribir(f"{i + 1}. {puntaje} puntos", fuente_texto, VERDE, 260, y)
                y += 35

        escribir("Presiona ESC para volver al menú", fuente_info, BLANCO, 190, 450)

        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    mostrando = False


def menu():
    mensaje = "Seleccione una opción"
    ejecutando = True

    while ejecutando:
        pantalla.fill(NEGRO)

        escribir("Juego de la Serpiente", fuente_titulo, VERDE, 150, 40)

        escribir("1. Iniciar Juego", fuente_texto, BLANCO, 80, 130)
        escribir("2. Instrucciones", fuente_texto, BLANCO, 80, 180)
        escribir("3. Créditos", fuente_texto, BLANCO, 80, 230)
        escribir("4. Mejores Puntajes", fuente_texto, BLANCO, 80, 280)
        escribir("5. Salir", fuente_texto, BLANCO, 80, 330)

        pygame.draw.rect(pantalla, BLANCO, (360, 120, 300, 270), 2)
        escribir("Información:", fuente_texto, AMARILLO, 400, 140)

        y = 180
        for linea in mensaje.split("\n"):
            escribir(linea, fuente_info, BLANCO, 380, y)
            y += 25

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_1:
                    juego()

                elif evento.key == pygame.K_2:
                    mensaje = (
                        "INSTRUCCIONES\n\n"
                        "Usa las flechas\n"
                        "del teclado.\n"
                        "Come la comida\n"
                        "y evita chocar."
                    )

                elif evento.key == pygame.K_3:
                    mensaje = (
                        "CRÉDITOS\n\n"
                        "Desarrollado por:\n"
                        "Gabriel David\n"
                        "Soledispa Mendoza"
                    )

                elif evento.key == pygame.K_4:
                    pantalla_mejores_puntajes()

                elif evento.key == pygame.K_5:
                    ejecutando = False

        pygame.display.update()
        reloj.tick(60)

    pygame.quit()
    sys.exit()


menu()