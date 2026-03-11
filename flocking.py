#!/usr/bin/env python3
"""Boids flocking algorithm."""
import sys, random, math
N=int(sys.argv[1]) if len(sys.argv)>1 else 20; W,H=60,25
class Boid:
    def __init__(self):
        self.x,self.y=random.uniform(0,W),random.uniform(0,H)
        self.vx,self.vy=random.uniform(-1,1),random.uniform(-1,1)
boids=[Boid() for _ in range(N)]
def step():
    for b in boids:
        cx=cy=sx=sy=ax=ay=n=0
        for o in boids:
            if o is b: continue
            d=math.hypot(o.x-b.x,o.y-b.y)
            if d<10: cx+=o.x; cy+=o.y; ax+=o.vx; ay+=o.vy; n+=1
            if d<3: sx+=b.x-o.x; sy+=b.y-o.y
        if n:
            b.vx+=(cx/n-b.x)*0.01+(ax/n-b.vx)*0.05; b.vy+=(cy/n-b.y)*0.01+(ay/n-b.vy)*0.05
        b.vx+=sx*0.05; b.vy+=sy*0.05
        s=math.hypot(b.vx,b.vy)
        if s>2: b.vx*=2/s; b.vy*=2/s
        b.x=(b.x+b.vx)%W; b.y=(b.y+b.vy)%H
for t in range(30):
    step()
    if t%10==0:
        grid=[[' ']*W for _ in range(H)]
        for b in boids:
            r,c=int(b.y)%H,int(b.x)%W; grid[r][c]='>'
        print(f"t={t}:"); [print(''.join(row)) for row in grid]; print()
