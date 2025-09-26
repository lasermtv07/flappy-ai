#!/usr/bin/python3
import pygame as pg
from bird import FlappyBird
from pipe import Pipe
import numpy as np
import random as rng
import math
from copy import deepcopy
import json
import os

def randomCrossover(a1,a2):
    out=deepcopy(a1)
    for i in range(len(out)):
        if len(np.shape(out))==2:
            for j in range(len(out[i])):
                if rng.randint(0,100)<50:
                    out[i,j]=a2[i,j]
        else:
            if rng.randint(0,100)<50:
                out[i]=a2[i]
    
    return out

pg.init()
screen=pg.display.set_mode((720/2,1280/2))
clock=pg.time.Clock()

BG=pg.image.load('gfx/bg.png')
FLOOR=pg.image.load('gfx/floor.png')
FONT=pg.font.SysFont(pg.font.get_default_font(),70)

t=0
t2=300
tpl=0
players=[FlappyBird(150) for i in range(50)]
if os.path.exists('weights.json'):
    with open('weights.json') as f:
        weights=json.load(f)
        f.close()
    for i in players:
        i.layer1=np.array(weights['layer1'])
        i.layer2=np.array(weights['layer2'])
        i.bias1=np.array(weights['bias1'])
pipes=[Pipe(500,rng.randint(-470,-200))]
score=0

while True:

    screen.fill((255,255,255))

    for e in pg.event.get():
        if e.type==pg.QUIT:
            pg.quit()
            exit(0)
        
        if e.type==pg.KEYDOWN:
            for i in players:
                i.jump()

    #background
    screen.blit(BG,(00,00))

    #pipes
    for i in pipes:
        i.step(tpl)
        i.draw(screen)

        if i.hitboxTop.colliderect(pg.Rect(50+43,0,1,1)) and not i.counted:
            score+=1
            i.counted=True
    t2-=2+tpl
    if math.floor(t2)<=0:
        pipes.append(Pipe(500,rng.randint(-470,-200)))
        t2=300
    if tpl<2:
        tpl+=0.0005

    #background 2: electric boogaloo
    screen.blit(FLOOR,(360-t,2))
    screen.blit(FLOOR,(-t,2))
    t+=2+tpl
    t=t%360

    #player
    isAlive=False
    for i in players:
        i.step()
        i.draw(screen)
        i.predict(pipes)
        isAlive=isAlive or i.alive
        for j in pipes:
            if i.hitbox.colliderect(j.hitboxTop) or i.hitbox.colliderect(j.hitboxBottom):
                i.alive=False

    #AI code
    #sorts sprites
    for i in range(len(players)):
        for j in range(len(players)-1):
            if players[j].score<players[j+1].score:
                tmp=players[j]
                players[j]=players[j+1]
                players[j+1]=tmp

    #generate new players
    if not isAlive:
        bestDic={
            'layer1':[[j for j in i] for i in players[0].layer1],
            'layer2':[[j for j in i] for i in players[0].layer2],
            'bias1':[i for i in players[0].bias1]
        }
        with open('weights.json','w') as f:
            json.dump(bestDic,f)
            f.close()
        new=[]
        for i in range(50):
            #a silly way to select two of the six best player
            rng1=rng.randint(0,1)
            rng2=rng.randint(0,1)
            while rng2==rng1:
                rng2=rng.randint(0,1)

            p1=players[rng1]
            p2=players[rng2]

            newP=FlappyBird(150)
            newP.layer1=deepcopy(p1.layer1)
            newP.layer2=deepcopy(p1.layer2)
            newP.bias11=deepcopy(p1.bias1)

            #crossover
            newP.layer1=randomCrossover(newP.layer1,p2.layer1)
            newP.layer2=randomCrossover(newP.layer2,p2.layer2)
            newP.bias1=randomCrossover(newP.bias1,p2.bias1)

            #mutation
            newP.layer1+=np.random.uniform(-0.15,0.15,np.shape(newP.layer1))
            newP.layer2+=np.random.uniform(-0.15,0.15,np.shape(newP.layer2))
            newP.bias1+=np.random.uniform(-0.15,0.15,np.shape(newP.bias1))

            new.append(newP)

        new.append(players[0])
        new.append(players[1])
        players=new
        pipes=[Pipe(500,rng.randint(-470,-200))]
        t2=225
        score=0

    #score
    print(score)
    text=FONT.render(str(score),False,(0,0,0))
    screen.blit(text,(360/2-10,10))
    pg.display.flip()
    clock.tick(60)