# -*- coding: utf-8 -*-
"""
Created on Wed Oct 25 03:13:02 2023

@author: Dominik

Todo: 
- Convert bounce code into the vectors
- change the bounce velocity flip into a spring like force
- do the same with the wall bounces
- add some fun cursor interactions
- add visual flair like object trails that fade out 
"""
# Imports / Init
import matplotlib.pyplot as plt
import numpy as np
import pygame
pygame.init()
rng = np.random.default_rng()

# Global Variables
G = 1             #univseral gravitation
dt = 0.005        #timestep
k_b = 1e8         #spring constant bounce
k_w = 100           #spring constant wall

# angle calc function
def trigvec(theta):
    return np.array([
        np.cos(theta),
        np.sin(theta)
        ],float)

# gravObject Class + Functions
class gravObject:
    def __init__(self,size,mass,pos,vel,acc=[0,0]):
        self.size = float(size)
        self.mass = float(mass)
        self.pos = np.array(pos,float) #[x ,y ]
        self.vel = np.array(vel,float) #[vx,vy]
        self.acc = np.array(acc,float) #[ax,ay]
        
    def interact(self,other):
        #useful calculations
        dist = other.pos - self.pos
        angle = np.arctan(dist[1]/dist[0]) if dist[0] !=  0 else np.pi/2 #angle from the horizontal
        distance = (sum(dist**2))**0.5
        
        #gravity calculations
        gravity = G * self.mass * other.mass / distance**2
        
        self.acc += (gravity * trigvec(np.abs(angle)) * np.sign(dist)) / self.mass
        other.acc -= (gravity * trigvec(np.abs(angle)) * np.sign(dist)) / other.mass
        
        # bounce off each other calcs
        
        if distance <=  self.size + other.size: #bounce code
            
            compress = (self.size + other.size) - distance
            spring = -1*k_b*compress/2
            
            self.acc += (spring * trigvec(np.abs(angle)) * np.sign(dist)) / self.mass
            other.acc -= (spring * trigvec(np.abs(angle)) * np.sign(dist)) / other.mass

        
def allInteract(objects): #no double interactions by iterating this way
    for i in range(len(objects)):
        for j in range(len(objects)):
            if i < j:
                objects[i].interact(objects[j])     

def updateMotion(objects): #updates acc, vel, pos of all objects
    for obj in objects:
        obj.vel += obj.acc * dt
        obj.pos += obj.vel * dt
        obj.acc = np.array([0,0],float)

def drawObjects(objects):
    screen.fill("white")
    for obj in objects:
        pygame.draw.circle(screen, pygame.Color(int(255*obj.mass/1e5),0,0), obj.pos, obj.size)

def bounce(objects): #handles bouncing off the walls
    for obj in objects:
        if obj.pos[0] < obj.size:
            spring = -1*k_w*(obj.pos[0]-obj.size)
            obj.acc[0] += spring
        if obj.pos[0] > window_width-obj.size:
            spring = -1*k_w*(obj.pos[0]-window_width+obj.size)
            obj.acc[0] += spring

        if obj.pos[1] < obj.size:
            spring = -1*k_w*(obj.pos[1]-obj.size)
            obj.acc[1] += spring
        if obj.pos[1] > window_height-obj.size:
            spring = -1*k_w*(obj.pos[1]-window_height+obj.size)
            obj.acc[1] += spring
                
def findvAngle(xv,yv):
    return np.arccos(xv/(xv**2+yv**2)**0.5)
    
# Window Init
window_width = 1000
window_height = 1000
screen = pygame.display.set_mode((window_width,window_height))

# Object Init
objects = []
for i in range(rng.integers(5,11,1)[0]):
    objects.append(gravObject(
        rng.integers(10,30,1),
        rng.integers(1e2,1e5,1),
        rng.integers(0,window_height,2),
        rng.integers(0,20,2)
        ))


'''
objects = [
    gravObject(10, 1e4 ,[250 ,250] ,[5 ,5] ),
    gravObject(20, 2e4 ,[500 ,700] ,[-3,0] ),
    gravObject(10, 1e4 ,[450 ,500] ,[1 ,0] ),
    gravObject(20, 2e4 ,[300 ,500] ,[0 ,-3]),
    gravObject(10, 1e4, [800, 500], [0 ,0] ),
    gravObject(20, 2e4, [600, 100], [0 ,0] ),
    gravObject(10, 1e4, [550, 900], [10,1] )
    ]

objects = [
    gravObject(100, 5e4 ,[700 ,500] ,[0 , 5]),
    gravObject(100, 5e4 ,[300 ,500] ,[0 ,-5])
    ]
'''
# main loop
clock = pygame.time.Clock()
running = True
while running:
    #clock.tick(1/dt)
    # Event Handlers
    for event in pygame.event.get():
        # Checks for game quit
        if event.type ==  pygame.QUIT:
            running = False
            
    # Drawing Functions / Lines
    drawObjects(objects)
    allInteract(objects)
    bounce(objects)
    updateMotion(objects)
    
    # Updates the display
    pygame.display.update()
    
    # End of loop
pygame.quit()
