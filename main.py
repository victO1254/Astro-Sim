import pygame
import random
import math

class Obj:
    def __init__(self,radius,mass,position,acc,color):
        self.radius = radius
        self.mass = mass
        self.position = position
        self.acc = acc
        self.color = color
    def paint(self,screen):
        pygame.draw.circle(screen,self.color,tuple(self.position),self.radius)
    def move(self,objs):
        for obj in objs:
            if obj != self:
                distance = math.sqrt(math.pow((obj.position[0]-self.position[0]),2)+math.pow((obj.position[1]-self.position[1]),2))
                if distance > self.radius+obj.radius:
                    force = obj.mass*self.mass/distance
                    speed = force/self.mass
                    self.acc[0]+= speed/distance*(obj.position[0]-self.position[0])
                    self.acc[1]+= speed/distance*(obj.position[1]-self.position[1])
                self.position[0] += self.acc[0]
                self.position[1] += self.acc[1]
            

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

planets=[]
for i in range(3):
    mass = random.randint(5,50)
    planets.append(Obj(radius=mass/2,mass=mass,position=[random.randint(50,1230),random.randint(50,670)],acc=[0,0],color=(random.randint(0,255),random.randint(0,255),random.randint(0,255))))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0,0,0))

    for planet in planets:
        planet.move(planets)
        planet.paint(screen)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()