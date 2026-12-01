import pygame as pg 
import random as rd
import math as mt
import time

pg.init()

X_tela = 800
Y_tela = 600
tela = pg.display.set_mode((X_tela, Y_tela))
pg.display.set_caption("ReciclA.I")
BG_cor = (255, 255, 255)
Lixos_tipo = ['Orgânico', 'Papel', 'Metal', 'Plástico', 'Vidro']
Lixos_cores = [(120, 64, 8), (0, 71, 171), (255, 218, 41), (255, 0, 0), (40, 114, 51)]
Lixeira_imagens = {
    'Papel': pg.Surface((100, 100)),
    'Metal': pg.Surface((100, 100)),
    'Orgânico': pg.Surface((100, 100)),
    'Plástico': pg.Surface((100, 100)),
    'Vidro': pg.Surface((100, 100)) }
Lixeira_imagens['Orgânico'].fill((120, 64, 8))
Lixeira_imagens['Papel'].fill((0, 71, 171))
Lixeira_imagens['Metal'].fill((255, 218, 41))
Lixeira_imagens['Plástico'].fill((255, 0, 0))
Lixeira_imagens['Vidro'].fill((40, 114, 51))
Lixeira_raio = 50
Lixo_raio = 25
Lixo_pos = (X_tela // 2, Y_tela // 2)
Lixo_tipo = rd.choice(Lixos_tipo)
Lixo_cor = Lixos_cores[Lixos_tipo.index(Lixo_tipo)]
Lixeira_posicao = []
dados_treinamento = []
classes_treinamento = []
dados_iniciais = [(120, 64, 8), (0, 71, 171), (255, 218, 41), (255, 0, 0), (40, 114, 51)]
tipos_iniciais = ['Orgânico', 'Papel', 'Metal', 'Plástico', 'Vidro']
dados_treinamento.extend(dados_iniciais)
classes_treinamento.extend(tipos_iniciais)

modo_jogo = None

def distancia_euclidiana(p1, p2):
    return mt.sqrt(sum([(a - b) ** 2 for a, b in zip(p1, p2)]))

def predizer_tipo_lixo(cor_lixo):
    distancias = []
    for i, cor_lixeira in enumerate(dados_treinamento):
        dist = distancia_euclidiana(cor_lixo, cor_lixeira)
        distancias.append((dist, classes_treinamento[i]))
        distancias.sort(key=lambda x: x[0])
    return distancias[0][1]

def Pentagono_Lixeiras():
    global Lixeira_posicao
    Lixeira_posicao.clear()
    Ang_inicial = mt.pi / 2
    dist = 200
    for i in range(5):
        Ang = Ang_inicial + i * (2 * mt.pi / 5)
        x = X_tela // 2 + int(dist * mt.cos(Ang))
        y = Y_tela // 2 + int(dist * mt.sin(Ang))
        Lixeira_posicao.append((x, y))
        tela.blit(Lixeira_imagens[Lixos_tipo[i]], (x - 50, y - 50))

def Lixo_verificacao(Lixo_pos, Lixo_tipo):
    x, y = Lixo_pos
    for i, (X_Lixeira, Y_Lixeira) in enumerate(Lixeira_posicao):
        dist = mt.sqrt((x - X_Lixeira)** 2 + (y - Y_Lixeira)** 2)
        if dist <= Lixeira_raio:
            if Lixos_tipo[i] == Lixo_tipo:
                return True
    return False

def movimentar_lixo():
    global Lixo_pos, Lixo_tipo, Lixo_cor
    Lixo_tipo = rd.choice(Lixos_tipo)
    Lixo_cor = Lixos_cores[Lixos_tipo.index(Lixo_tipo)]
    Dado = 0.3
    if rd.random() < Dado:
        tipo_predito = rd.choice(Lixos_tipo)
    else:
        tipo_predito = predizer_tipo_lixo(Lixo_cor)
    
    lixeira_idx = Lixos_tipo.index(tipo_predito)
    X_Lixeira, Y_Lixeira = Lixeira_posicao[lixeira_idx]
    dx = X_Lixeira - Lixo_pos[0] + rd.randint(-5, 5)
    dy = Y_Lixeira - Lixo_pos[1] + rd.randint(-5, 5)
    Lixo_pos = (Lixo_pos[0] + dx, Lixo_pos[1] + dy)
    
    if Lixo_verificacao(Lixo_pos, Lixo_tipo):
        print(f"Lixo {Lixo_tipo} colocado corretamente na lixeira de {tipo_predito}!")
        dados_treinamento.append(Lixo_cor)
        classes_treinamento.append(Lixo_tipo)
    else:
        print(f"Lixo {Lixo_tipo} foi colocado na lixeira errada!")

def tela_inicial():
    
    global modo_jogo
    font = pg.font.Font(None, 30)
    titulo = font.render('ReciclA.I', True, (0, 0, 0))
    texto_manual = font.render('Modo Manual', True, (0, 0, 0))
    texto_automatico = font.render('Modo Automático', True, (0, 0, 0))
    texto_sair = font.render('Sair', True, (0, 0, 0))

    botao_manual = pg.Rect(300, 200, 200, 50)
    botao_automatico = pg.Rect(300, 300, 200, 50)
    botao_sair = pg.Rect(300, 400, 200, 50)

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                return

            if event.type == pg.MOUSEBUTTONDOWN:
                if botao_manual.collidepoint(event.pos):
                    modo_jogo = 'manual'
                    return
                elif botao_automatico.collidepoint(event.pos):
                    modo_jogo = 'automatico'
                    return
                elif botao_sair.collidepoint(event.pos):
                    pg.quit()
                    return
        
        tela.fill(BG_cor)
        tela.blit(titulo, (X_tela // 2 - titulo.get_width() // 2, 50))
        pg.draw.rect(tela, (200, 200, 200), botao_manual)
        pg.draw.rect(tela, (200, 200, 200), botao_automatico)
        pg.draw.rect(tela, (200, 200, 200), botao_sair)
        tela.blit(texto_manual, (X_tela // 2 - texto_manual.get_width() // 2, 210))
        tela.blit(texto_automatico, (X_tela // 2 - texto_automatico.get_width() // 2, 310))
        tela.blit(texto_sair, (X_tela // 2 - texto_sair.get_width() // 2, 410))

        pg.display.update()

def adicionar_botao_voltar():
    font = pg.font.Font(None, 30)
    texto_voltar = font.render('Sair', True, (0, 0, 0))
    # Botão menor e posicionado no canto inferior esquerdo
    botao_voltar = pg.Rect(10, Y_tela - 60, 150, 40)

    return texto_voltar, botao_voltar

def jogo_manual():
    global Lixo_pos, Lixo_tipo, Lixo_cor, dados_treinamento, classes_treinamento
    Pentagono_Lixeiras()  
    clock = pg.time.Clock()
    arrastando = False  # Variável para controlar o início do arraste

    texto_voltar, botao_voltar = adicionar_botao_voltar()

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                return
            if event.type == pg.MOUSEBUTTONDOWN:
                # Se o clique foi no lixo, começa a arrastar
                x, y = event.pos
                dist = mt.sqrt((x - Lixo_pos[0])**2 + (y - Lixo_pos[1])**2)
                if dist <= Lixo_raio:
                    arrastando = True
                elif botao_voltar.collidepoint(event.pos):
                    return  # Volta ao menu
        
            elif event.type == pg.MOUSEBUTTONUP:
                # Quando o clique é solto, verifica se o lixo foi colocado na lixeira
                if arrastando:
                    if Lixo_verificacao(Lixo_pos, Lixo_tipo):
                        print(f"Lixo {Lixo_tipo} colocado corretamente!")
                        dados_treinamento.append(Lixo_cor)
                        classes_treinamento.append(Lixo_tipo)
                    else:
                        print(f"Lixo {Lixo_tipo} foi colocado na lixeira errada!")
                    # Reseta a posição do lixo no centro
                    Lixo_pos = (X_tela // 2, Y_tela // 2)
                    Lixo_tipo = rd.choice(Lixos_tipo)
                    Lixo_cor = Lixos_cores[Lixos_tipo.index(Lixo_tipo)]
                    arrastando = False
            elif event.type == pg.MOUSEMOTION:
                if arrastando:
                    Lixo_pos = event.pos  # Durante o arraste, atualiza a posição do lixo

        tela.fill(BG_cor)
        Pentagono_Lixeiras()
        pg.draw.circle(tela, (0, 0, 0), Lixo_pos, Lixo_raio + 5)
        pg.draw.circle(tela, Lixo_cor, Lixo_pos, Lixo_raio)
        pg.draw.rect(tela, (200, 200, 200), botao_voltar)
        tela.blit(texto_voltar, (X_tela // 10 - texto_voltar.get_width() // 2, Y_tela - 55))

        pg.display.update()
        clock.tick(60)

def jogo_automatico():
    global Lixo_pos, Lixo_tipo, Lixo_cor, dados_treinamento, classes_treinamento
    Pentagono_Lixeiras()
    clock = pg.time.Clock()

    texto_voltar, botao_voltar = adicionar_botao_voltar()

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                return
            elif event.type == pg.MOUSEBUTTONDOWN:
                if botao_voltar.collidepoint(event.pos):
                    return  # Volta ao menu
        
        tela.fill(BG_cor)
        movimentar_lixo()
        Pentagono_Lixeiras()
        pg.draw.circle(tela, (0, 0, 0), Lixo_pos, Lixo_raio + 5)
        pg.draw.circle(tela, Lixo_cor, Lixo_pos, Lixo_raio)
        pg.draw.rect(tela, (200, 200, 200), botao_voltar)
        tela.blit(texto_voltar, (X_tela // 10 - texto_voltar.get_width() // 2, Y_tela - 55))

        pg.display.update()
        clock.tick(60)
        time.sleep(0.3)

def iniciar_jogo():
    tela_inicial()
    if modo_jogo == 'manual':
        jogo_manual()
    elif modo_jogo == 'automatico':
        jogo_automatico()

iniciar_jogo()