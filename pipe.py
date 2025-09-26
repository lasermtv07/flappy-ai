import pygame as pg
import numpy as np

class Pipe:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.sprite=pg.image.load('gfx/pipe.png')
        self.hitboxTop=pg.Rect(self.x,self.y,56,510)
        self.hitboxBottom=pg.Rect(self.x,self.y+670,56,510)
        self.counted=False

    def step(self,tpl):
        self.x-=(2+tpl)
        self.hitboxTop=pg.Rect(self.x,self.y,56,510)
        self.hitboxBottom=pg.Rect(self.x,self.y+670,56,510)

    def draw(self,screen:pg.Surface):
        self.screen=screen
        screen.blit(self.sprite,(self.x,self.y))
    
    def color(self):
        try:
            screen=self.screen
            pg.draw.rect(screen,(0,0,0),self.hitboxTop,2)
            pg.draw.rect(screen,(0,0,0),self.hitboxBottom,2)
        except:
            pass
