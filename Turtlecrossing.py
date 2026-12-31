from turtle import Turtle
class TurtleCrosser(Turtle):
    def __init__(self):
        super().__init__()
        self.y_move=30
        self.shape("turtle")
        self.color("green")
        self.penup()
        self.goto(0,-370)
    def move_up(self):
        next_y=self.ycor()+self.y_move
        if self.define_boundary(next_y):
            self.setheading(90)
            self.goto(self.xcor(),next_y)     
    def move_down(self):
         next_y=self.ycor()-self.y_move
         if self.define_boundary(next_y):
             self.setheading(270)
             self.goto(self.xcor(), next_y)
    def define_boundary(self,next_y):
        return -380<=next_y<=390 # the max coordinate is 370 so 
    def turtle_win(self,level):
        if self.ycor()>=380:
            print(f"Congratulation, you complete this level {level}")
            self.turtle_reset()
            return True
        return False
    def turtle_reset(self):
        self.goto(0,-370)
        self.setheading(90)
        
        
        
        
    