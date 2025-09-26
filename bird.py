import pygame as pg
import numpy as np

class FlappyBird:
    def __init__(self,y):
        self.y=y
        self.sprite=pg.image.load('gfx/bird.png')

        self.t=0
        self.hitbox=pg.Rect(50,self.y,43,31)
        self.alive=True
        self.score=0

        self.layer1=np.random.rand(3,3)
        self.bias1=np.random.rand(3)
        self.layer2=np.random.rand(3,2)

    def predict(self,pipes):
            closestPipe=pipes[0]
            for i in pipes:
                if i.x>50 and (i.x<closestPipe.x or closestPipe.x<50):
                    closestPipe=i
            
            closestPipe.color()
            
            secondClosestPipe=closestPipe
            if len(pipes)>pipes.index(closestPipe)+1:
                secondClosestPipe=pipes[pipes.index(closestPipe)+1]
            secondClosestPipe.color()
            #neural net
            inp=np.array([self.y,closestPipe.x,closestPipe.y+510+80])
            l1=np.dot(inp,self.layer1)
            l1=l1+self.bias1
            
            #activation function - RELu
            for i in range(len(l1)):
                l1[i]=l1[i]+abs(l1[i])/2
            
            l2=np.dot(l1,self.layer2)
            
            if l2[1]>l2[0]:
                self.jump()

    def step(self):
        if not self.alive:
            return
        
        self.y+=(self.t/60)*9.82*1.5
        self.t+=1
        self.hitbox=pg.Rect(50,self.y,43,31)
        self.score+=1

        if self.y>530-40 or self.y<0:
            self.alive=False
    
    def jump(self):
        self.t=-25

    def draw(self,screen:pg.Surface):
        if not self.alive:
            return

        #rotation
        newT=None
        if abs(self.t)>25:
            newT=(abs(self.t)/self.t)*25
        else:
            newT=self.t
        newSprite=pg.transform.rotate(self.sprite,-1*newT*(45/25))

        screen.blit(newSprite,(50,self.y))
        #pg.draw.rect(screen,(255,0,0),self.hitbox,2)
