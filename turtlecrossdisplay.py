from turtle import Turtle
FONT = ("Courier", 24, "normal")
direction="center"

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.highest_score=0
        self.score=0
        self.level=1
        self.color('white')
        self.penup()
        self.hideturtle()
        self.goto(370,0)
        self.read_highest_score()
        self.update_score()
        
    def update_score(self):
        self.clear()
        self.write(
            f'Current score: {self.score}, Current level: {self.level}',
            align=direction,
            font=FONT
            )
        
    def level_up(self):
        self.increase_score()
        self.level+=1
        print(f"Congratulation for finishing level {self.level}")
        self.update_score()
        
    def increase_score(self):
        self.score+=1
    def eval_score(self, level_completed):
        print("EVAL SCORE CALLED:", level_completed)
        print("LEVEL BEFORE:", self.level)
        if self.level==10 and level_completed:
            self.increase_score()
            self.update_score()
            return True
        elif level_completed:
            self.level_up()
            return False
    def game_over(self):
        self.clear()
        self.goto(0,300)
        self.write("Gameover",align=direction)
        self.goto(0,200)
        self.write(f"Final_score:{self.score}",align=direction, font=FONT)
        self.goto(50,250)
        self.update_highest_score()
        self.write(f'Highest_score:{self.highest_score}',align=direction, font=FONT)
        
    def read_highest_score(self):
        try:
            with open("turtlecrossdata.txt","r") as file:
                self.highest_score=int(file.read())
        except FileNotFoundError:
            print("No such file found.")
            self.highest_score=0
            
    def write_highest_score(self):
        with open("turtlecrossdata.txt","w") as file:
            self.high_score=file.write(str(self.highest_score))
    def update_highest_score(self):
        if self.score>self.highest_score:
            self.highest_score=self.score
            self.write_highest_score()
    
            
        
            
            
        
        
        
            
            
    
    
        
        
        
    
    

