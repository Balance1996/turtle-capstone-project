from turtle import Turtle,Screen
import random
class CarManager:
    def __init__(self,screen):
        self.screen=screen
        self.set_x=370
        self.car_storage=[]
        self.traffic_speed=10
        self.lanes=[-250, -200, -150, -100, -50, 0, 50, 100, 150, 200, 250]
        self.pace=[10,15,20,25,30,35,40,45,50,55]
    def color_combo(self):
        r=random.randint(0,255)
        g=random.randint(0,255)
        b=random.randint(0,255)
        unique_color=(r,g,b)
        return unique_color
    
    def car_spawn(self, suitable_lane):
        rusher=Turtle()
        rusher.shape("square")
        rusher.shapesize(stretch_len=5, stretch_wid=1)
        rusher.color(self.color_combo())
        rusher.penup()
        rusher.goto(self.set_x,suitable_lane)
        self.car_storage.append(rusher)
    def manage_traffic(self):
        set_y = random.choice(self.lanes)
        near_car = (self.set_x, set_y)
        
    
        collision_flag=False
        for car in self.car_storage:
            diff_pos = car.distance(near_car)
            

            if diff_pos < 50:
                
                collision_flag=True
                break
        if not collision_flag:
            self.car_spawn(set_y)
        self.screen.ontimer(self.manage_traffic,500)#implement regardless of the flag
        
        
    def move_car(self):
        for car in self.car_storage:
            car.setheading(180)
            car.forward(30)
        
    def increase_speed(self,level,level_complete):
        if level_complete is True:
            index=level-1
            self.traffic_speed=self.pace[index]
    def detect_collision(self, player):
        for car in self.car_storage:
            #print(car.distance(player))
            if car.distance(player)<=50:
                print("Collision True")
                return True
        return False
    
            
        
            
            
            
        
            
        
    
        
      
        
        