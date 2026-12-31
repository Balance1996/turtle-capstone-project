from turtlecarmanager import CarManager
from turtlecrossdisplay import Scoreboard
from Turtlecrossing import TurtleCrosser
from turtle import Turtle,Screen

screen=Screen()
screen.setup(width=800,height=800)
screen.bgcolor("black")
screen.colormode(255)
screen.tracer(0)
manager=CarManager(screen)
display=Scoreboard()
player=TurtleCrosser()


screen.listen()
screen.onkey(player.move_up,"w")
screen.onkey(player.move_down,"s")

def game_loop():
    manager.move_car()

    if manager.detect_collision(player):
        display.update_highest_score()
        display.game_over()
        screen.update()
        return
    #print(player.ycor())
    if player.turtle_win(display.level):
        print("TURTLE WIN RETURNED TRUE")
        game_won = display.eval_score(True)
        print("CURRENT LEVEL:", display.level)

        if game_won:
            display.update_highest_score()
            screen.update()
            return
        else:
            manager.increase_speed(display.level, True)
            print("CURRENT TRAFFIC SPEED:", manager.traffic_speed)

    screen.update()

    # Schedule the next game-loop iteration
    screen.ontimer(game_loop, 50)


if __name__ == "__main__":
    # Start traffic spawning ONCE
    manager.manage_traffic()

    # Start the game loop
    screen.ontimer(game_loop, 50)

    screen.exitonclick()
