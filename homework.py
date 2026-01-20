import pygame as py
import sys
import random as r
import time
import math

class Ob1:
    def __init__(self,x,y,s,c):
        self.__px = x
        self.__py = y
        self.__size = s
        self.__dirx = r.random() - 0.5
        self.__diry = r.random() - 0.5
        self.__color = c
        
    def move(self,screen_size):
        self.__px += self.__dirx
        self.__py += self.__diry
        
        if self.__px <= 0 or self.__size >= screen_size[0]:
            self.__dirx *= -1
        if self.__py <= 0 or self.__size >= screen_size[1]:
            self.__diry *= -1
        
    def draw(self,screen):
        py.draw.circle(screen,self.__color,(int(self.__px),int(self.__py)),self.__size)
        
    def check_area(self):
        dir_x = self.__px-[0]
        dir_y = self.__py-[1]
        return math.sqrt(dir_x**2 + dir_y**2) <= self.__size
    
    def check_screen_size(self,pos):
        pass
        
    @staticmethod
    def createdot(screen_size):
        tmpx = r.randint(0,screen_size[0])
        tmpy = r.randint(0,screen_size[1])
        tmpsize = r.randint(10,50)
        R = r.randint(128,255)
        G = r.randint(128,255)
        B = r.randint(128,255)
        color = (R,G,B)
        return Ob1(tmpx,tmpy,tmpsize,color)
        
    @staticmethod
    def createdot_xy(pos):
        tmpx = pos[0]
        tmpy = pos[1]
        tmpsize = r.randint(10,50)
        R = r.randint(128,255)
        G = r.randint(128,255)
        B = r.randint(128,255)
        color = (R,G,B)
        return Ob1(tmpx,tmpy,tmpsize,color)
py.init()
SHW = (1000,800)
bgcolor = (0,0,0)
fontcolor = (255,255,255)
screen = py.display.set_mode(SHW)
py.display.set_caption("First_game")

running = True
fps = 60
gameclock = py.time.Clock()

game_var = {}

def setup_dot():
    total_dot = 100
    tmp_dots = []
    for i in range(total_dot):
        tmp_dots.append(Ob1.createdot(SHW))
    return tmp_dots

def new_round(game_var):
    game_var['dots'] = setup_dot()
    game_var['dots_time'] = time.time()
    
new_round(game_var)
game_var['game_round'] = 60
game_var['game_font1'] = py.font.Font(None,40)
print("Setup")
    
while running:
    screen.fill(bgcolor)
    for ev in py.event.get():
        if ev.type == py.QUIT:
            print("Event Quit")
            running = False
            
        elif ev.type == py.MOUSEBUTTONDOWN:
            print(ev.pos)
            tmp_new = Ob1.createdot_xy(ev.pos)
            game_var['dots'].append(tmp_new)
            
        #help
        elif ev.type:
            pass

    if time.time() > game_var['dots_time'] + 5:
        new_round(game_var)
        
    for o1 in game_var['dots']:
        o1.move(SHW)
        o1.draw(screen)
        
    counting = time.time() - game_var['dots_time']
    txt = game_var['game_font1'].render(f"{counting:.2f} Secs",True,fontcolor)
    screen.blit(txt,(SHW[0]-200,50))
    py.display.flip()
    gameclock.tick(fps)
    
print("Exit")
py.quit()
sys.exit()