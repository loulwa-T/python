import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
class ball():
    def __init__(self,x,y,radius,color):
     self.x=x
     self.y=y
     self.radius=radius
     self.color=color
    
    def display(self):
       print(self.x,self.y,self.radius,self.color)
    def draw(self):
       pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)

s1=ball(100,100,50,"pink")
while True:
   screen.fill("yellow")
   s1.draw()
   pygame.display.update()
   for event in pygame.event.get():
      if event.type==pygame.QUIT:
         pygame.quit()