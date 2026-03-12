from py_compile import main

import glfw
import numpy as np # lembre de instalar o mumpy usando: pip install numpy
from OpenGL.GL import *
import sys

# pontos dos vértices do triângulo
pA = np.array([-0.5, -0.5])
pB = np.array([0.5, -0.5])
pC = np.array([0.0, 0.5])

loop = 200 # aumente esse valor para melhorar a qualidade da imagem, acima de 500 a animação já fica muito lenta

# variáveis para animação
progress = 0
speed = 3 # 1 a 5, a depender do tamanho do loop, para evitar que fique muito lento ou muito rápido

def init():
    glClearColor(0, 0, 0, 0)

def render():
    global progress

    glClear(GL_COLOR_BUFFER_BIT)

    glPointSize(5) # define o tamanho dos pontos
    glBegin(GL_POINTS)
    for alpha in range(0, int(progress)):
        alpha /= loop # normaliza o valor de alpha para o intervalo [0, 1]
        for beta in range(0, loop):
            beta /= loop # normaliza o valor de beta para o intervalo [0, 1]
            Q = beta * pA * (1 - alpha) + alpha * beta * pB + pC * (1 - beta) # fórmula de interpolação, ponto Q recebe um array com as coordenadas x e y calculadas a partir dos pontos A, B e C
            glColor3f(beta * (1 - alpha), alpha * beta, (1 - beta)) # cor baseada na posição do ponto, para criar um efeito de degradê
            glVertex2f(Q[0], Q[1]) # desenha o ponto Q
    glEnd()

    # aumenta o progresso da animação
    if progress < loop:
        progress += speed

def main():
    if not glfw.init():
        sys.exit()

    window = glfw.create_window(800, 600, "Triangulo Interpolação Animado", None, None)

    if not window:
        glfw.terminate()
        sys.exit()

    glfw.make_context_current(window)
    init()
    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        glfw.swap_buffers(window)
        glfw.wait_events_timeout(1/60) # limita a taxa de quadros para 60 FPS

    glfw.terminate()

if __name__ == "__main__":

    main()  
