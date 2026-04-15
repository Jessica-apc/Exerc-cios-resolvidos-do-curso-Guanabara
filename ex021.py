import pygame #Importando a biblioteca pygame
import time


pygame.init() #Iniciando o pygame
pygame.mixer.music.load("ex021.mp3") #Carregando o arquivo de audio
pygame.mixer.music.play() #Tocando o arquivo de audio
time.sleep(10) #Aqui está pedindo para o sistema esperar 10segundos antes de fechar dando tempo para a musica tocar
