# turtle-capstone-project
This project implements turtle crossing across the northern border in the midst of the crowded traffic
Turtle crossing capstone project
# Turtle Crossing — Capstone Project

## 1. Project Aim

The purpose of this project is to develop a Turtle Crossing game in which cars continuously spawn across different lanes and move from right to left. The player's objective is to guide the turtle safely from the bottom of the screen to the top while avoiding oncoming traffic.

Each successfully completed level increases the player's score by one point, while the traffic becomes progressively faster.

## 2. Programming Concepts Applied

The main programming concepts applied in this project include:

- **Object-Oriented Programming (OOP):** I chose OOP to separate the responsibilities of different classes, allowing me to manage the game's components more effectively while reducing complexity in the main game loop. Each class handles its own responsibilities and communicates with the main program when required.

- **Guard Clauses:** I used guard clauses to handle conditions that require early exits or prevent unnecessary execution. These include collision detection and level-completion checks, helping the game respond appropriately to different situations.

- **While Loop:** The while loop maintains the main game cycle, allowing the game to continuously run and update until a game-ending condition is reached.

- **If/Else Statements:** These control the game's decision-making process, determining what should happen depending on the current game state, such as collisions, successful level completion, and game-over conditions.

## 2. Architecture and Coordination

### Class: CarManager

`CarManager` is a coordinator class rather than a Turtle object itself. Its primary responsibility is to manage multiple car Turtle objects, including their creation, positioning, movement and traffic-related behaviour.

**Attributes**

- `self.screen`: Stores the Screen object used for screen-related operations.
- `self.set_x`: Defines the horizontal spawning coordinate of the cars, set at 370.
- `self.car_storage`: A list that stores references to the individual car Turtle objects created during gameplay.
- `self.traffic_speed`: Determines the initial traffic movement speed, starting at 10.
- `self.lanes`: Stores the possible vertical coordinates where cars can spawn.
- `self.pace`: Contains the available speed progression values used to increase traffic speed as the player advances through successive levels.

**Methods**

**1. `color_combo()`**

Generates random RGB colour combinations, allowing each spawned car to have a variety of colours.

**2. `car_spawn(self, suitable_lane)`**

The primary responsibility of this method is to create and configure a new car Turtle object. Each car is assigned a square shape with a length of 5 and a width of 1, along with a randomly generated colour.

The method positions the newly created car at the predefined horizontal coordinate and the suitable vertical lane supplied through the `suitable_lane` parameter."The suitable_lane parameter receives a randomly selected vertical coordinate from self.lanes, which determines the spawning position of the newly created car." Finally, the car object is appended to `self.car_storage` so that it can be managed during subsequent gameplay.

**3. `manage_traffic()`**

The `manage_traffic()` method manages traffic spawning by checking the distance between nearby cars stored in `car_storage`. It uses a distance threshold of 50 to maintain sufficient spacing between cars and prevent them from spawning too close together.

A `collision_flag` is used to determine whether the spawning conditions are suitable. If a spacing conflict is detected, the flag becomes `True`, preventing a new car from spawning. Otherwise, a new car is spawned at the selected lane.

The method also uses `ontimer()` to schedule its next execution every 500 milliseconds, allowing traffic spawning to continue throughout the game.

**4. `move_car()`**

The `move_car()` method controls the westbound movement of the traffic by moving each car Turtle object forward by 30 pixels in its current heading direction. Since the cars face west (180 degrees), they move from right to left across the screen.

**5. `increase_speed(level_complete)`**

The `increase_speed()` method manages traffic speed progression when the player successfully completes a level.

When `level_complete` evaluates to `True`, the method uses the relationship between the game level and the list index to retrieve the appropriate speed from `self.pace`.

Since Python list indices begin at 0 while the game levels begin at 1, I use `index = level - 1` to obtain the corresponding speed value. The retrieved value is then assigned to `self.traffic_speed`, updating the traffic speed for the next level.\

Level-to-index relationship
Game level	List index
1	0
2	1
3	2
4	3
Index = level − 1

**6. `detect_collision(player)`**

The `detect_collision()` method checks whether the player-controlled Turtle object has collided with any incoming car. It compares the distance between the player and each car against the collision threshold.

If a collision is detected, the method returns `True`; otherwise, it returns `False`.


### Class: TurtleCrosser

`TurtleCrosser` is a child class that inherits from Python's built-in `Turtle` class. By calling `super().__init__()`, it inherits the existing Turtle methods and attributes, allowing me to customise the player-controlled turtle without recreating its basic functionality.

**Attributes**

- `self.y_move`: Determines the vertical movement distance of the player, controlling how many pixels the turtle moves when the player provides an upward or downward input.
- Shape: The player's appearance is configured as a turtle.
- Colour: Green.
- Starting coordinates: The player begins at the bottom-centre position of the screen, at `(0, -370)`.

**Methods**

**1. `define_boundary(self, next_y)`**

The `define_boundary()` method determines whether the player's proposed vertical position is within the permitted screen boundaries.

The `next_y` parameter represents the resulting vertical coordinate after the player's movement is applied.

During testing, I discovered that the turtle could only reach a maximum y-coordinate of 370. I investigated this behaviour using `print(player.ycor())` and subsequently adjusted the boundary condition to `-380 <= next_y <= 390`.

This allowed the player to reach the intended upper boundary while remaining within the permitted movement range.


**2. `move_up()`**

The `move_up()` method calculates the player's next vertical coordinate by adding `self.y_move` to the current y-coordinate.

For example, if the player's current y-coordinate is 200 and `self.y_move` is 30, the resulting coordinate will be 230.

Before moving, the method passes `next_y` to `define_boundary()` to verify that the proposed position is within the permitted screen boundaries. If the condition is satisfied, the turtle faces north at 90 degrees and moves to the new coordinate using `goto()`.

**3. `move_down()`**

The `move_down()` method performs the opposite operation of `move_up()`. It calculates the next vertical coordinate by subtracting `self.y_move` from the current y-coordinate.

The resulting `next_y` value is passed to `define_boundary()` to ensure that the proposed position remains within the permitted boundaries. If valid, the turtle faces south at 270 degrees before moving to the new coordinates using `goto()`.

**4. `turtle_win(level)`**

The `turtle_win()` method manages the player's successful level completion. When the player's vertical coordinate reaches or exceeds the winning threshold of 380, the method displays a congratulatory message and coordinates the player's reset.

The `level` parameter receives the current game level, allowing the method to display or reference the player's progression. The turtle is then returned to its original starting position and restored to its north-facing direction, ready for the next level.

**5. `turtle_reset()`**

The `turtle_reset()` method restores the player-controlled turtle to its original starting position at `(0, -370)` after successfully completing a level. It also resets the turtle's heading to 90 degrees (north), ensuring that the player is correctly positioned and oriented for the next level.

This method separates the player's reset functionality from the level-completion logic in `turtle_win()`, making the code easier to maintain and reuse.

**How it coordinates with `turtle_win(level)`**

The `turtle_win(level)` method identifies successful level completion and displays the congratulatory message. It then calls `turtle_reset()` to restore the player's position and orientation..

## Scoreboard Class

The `Scoreboard` class inherits from Python's `Turtle` class. Its `__init__()` initializer establishes several important attributes, including `self.highest_score`, `self.score` and `self.level`, which track the highest recorded score, current score and current game level respectively. The current score starts at `0`, while the initial level is set to `1`. The highest score is retrieved from the saved data.

The scoreboard is positioned at `(370, 0)` and uses white text for visibility against the black background. It also provides methods such as `read_highest_score()` and `update_score()` to retrieve the saved record and refresh the displayed game information.

### Method Responsibilities

**1. `update_score(self)`:**

This method clears the previous scoreboard display and writes the latest score and current level using the inherited `write()` method. The font is set to Courier, size 24, with normal styling. I chose Courier because I like its classic appearance. The text alignment is set to `center` to keep the scoreboard clearly presented.

**2. `increase_score(self)`:**

This helper method increases the current score. It can be called by other methods when the player earns additional points.

**3. `level_up(self)`:**

This method coordinates `increase_score()` and `update_score()` to implement the level progression and scoring mechanics. It also displays a congratulatory message when a level is completed before refreshing the scoreboard with the updated information.

**4. `eval_score(self, level_completed)`:**

This method evaluates whether the player has completed the current level and determines whether the final-level scoring condition has been met.

It checks two conditions:
- Whether the current level is the final level (`self.level == 10`).
- Whether the player has completed that level (`level_completed == True`).

Both conditions must be satisfied before the final scoring logic executes. When the player completes level 10, `increase_score()` increases the previous score, and `update_score()` refreshes the displayed result.

| Current level | `level_completed` | Interpretation |
|---:|---|---|
| 9 | False | The player has not completed the current level. |
| 10 | False | The player has reached the final level but has not completed it. |
| 10 | True | The player has completed the final level and qualifies for the final scoring update. |

### OOP Coordination

The methods work together to manage the scoring and level-completion mechanics.

- `level_up()` → `increase_score()` → `update_score()`
- `eval_score()` → evaluate completion conditions → `increase_score()` → `update_score()`

This separation of responsibilities allows the `Scoreboard` class to manage score changes, level progression and visual updates in an organised manner.

### `game_over(self)`

The `game_over()` method is responsible for clearing the previous display and presenting the final game results. It positions and displays the game-over message, the player's final score and the highest score.

### `read_highest_score(self)`

The `read_highest_score()` method retrieves the previously saved highest score from `turtlecrossdata.txt`. It opens the file in read mode (`"r"`) and assigns the retrieved value to `self.highest_score`.

If the file does not exist, a `FileNotFoundError` is caught, and `self.highest_score` is initialized to `0`. This ensures that the game can still run even when no previous high-score record is available.

### `write_highest_score(self)`

The `write_highest_score()` method is responsible for saving the updated `self.highest_score` value to the data file. This allows the highest score to persist between game sessions.

### `update_highest_score(self)`

The `update_highest_score()` method compares the player's current score (`self.score`) against the existing highest score (`self.highest_score`).

If the current score is greater, the method updates `self.highest_score` with the new value and coordinates with `write_highest_score()` to save the record.

### OOP Coordination

The `Scoreboard` class provides the methods for displaying game results and managing high-score persistence. However, the main program (`turtlecrossmain.py`) determines when these methods are executed.

The main program coordinates the display object to execute `game_over()` first, followed by `update_highest_score()`. This separates the responsibility of displaying the final results from the responsibility of evaluating and saving a new high score.

**Method coordination:**

```text
turtlecrossmain.py
       |
       v
display.game_over()
       |
       v
Clear previous display
       |
       v
Display final game results
       |
       v
display.update_highest_score()
       |
       v
Compare current score with highest score
       |
       +---- New record?
                 |
                 Yes
                  |
                  v
       display.write_highest_score()
                  |
                  v
          Save new record
```

**Key OOP concept:** The `Scoreboard` class encapsulates the methods for score management, while the main program coordinates their execution. This demonstrates how separate objects and methods can work together without placing every responsibility inside a single method.

### `turtlecrossmain.py` — Screen Setup and Object Coordination

`turtlecrossmain.py` serves as the central coordination point between the `CarManager`, `Scoreboard` and `TurtleCrosser` classes.

The most important Turtle object in this setup is `screen`, which provides the visual environment for the game. The screen dimensions are configured to 800 × 800 pixels, with a black background. `screen.colormode(255)` enables the use of RGB colour combinations within the 0–255 range.

`screen.tracer(0)` disables automatic screen updates, allowing Turtle objects to change their positions or appearances without immediately refreshing the visible screen. This gives the program greater control over when screen updates occur through `screen.update()`.

The object-instantiation process creates instances of the `CarManager`, `Scoreboard` and `TurtleCrosser` classes. These instances are assigned to the reference variables `manager`, `display` and `player`, respectively. This allows the main program to access their methods and attributes when coordinating the game.

The `screen` object is also passed as an argument to the `CarManager` constructor. This allows the manager to access the shared Turtle screen when creating and coordinating multiple car objects.

Finally, `screen.listen()` enables the Turtle screen to receive keyboard input. The `screen.onkey()` method binds specific keyboard keys to the player's movement methods:

- `screen.onkey(player.move_up, 'w')` binds the W key to the player's upward movement.
- `screen.onkey(player.move_down, 's')` binds the S key to the player's downward movement.

This establishes the keyboard interaction mechanism, allowing the player to control the Turtle object through the main program.

### `game_loop()` — Main Game Coordination

The `game_loop()` function acts as the central coordinator of recurring gameplay. It brings together traffic movement, collision detection, player progression, score management and screen refreshing.

**1. Traffic movement**

```python
manager.move_car()
```

The `move_car()` method coordinates the movement of existing car Turtle objects managed by `CarManager`. It updates their positions so that traffic continues moving across the screen.

**2. Collision detection and game over**

```python
if manager.detect_collision(player):
    display.update_highest_score()
    display.game_over()
    screen.update()
    return
```

A guard clause checks whether the player's Turtle object has collided with an approaching car. The `detect_collision(player)` method evaluates the distance between the player and the car objects against the collision threshold, returning a Boolean value.

If a collision is detected, the program coordinates with two `Scoreboard` methods:

- `display.update_highest_score()` compares the player's current score against the previously recorded highest score. If the current score is greater, it updates and saves the new record.
- `display.game_over()` clears the previous display and presents the game-over message, final score and highest-score information.

The subsequent `screen.update()` refreshes the screen so that the final game-over display becomes visible. Finally, `return` terminates the current execution of `game_loop()`.

**3. Player progression and level evaluation**

```python
if player.turtle_win(display.level):
    game_won = display.eval_score(True)
```

The next condition checks whether the player has successfully crossed the boundary associated with the current level.

If the player reaches the required boundary, `display.eval_score(True)` evaluates whether the completed level is also the final level of the game. Its Boolean return value is assigned to `game_won`.

There are two possible outcomes:

**A. Final victory**

```python
if game_won:
    display.update_highest_score()
    screen.update()
    return
```

If `game_won` is `True`, the player has completed the final level. The program updates the highest-score record if necessary, refreshes the screen and terminates the current game-loop execution.

**B. Progression to another level**

```python
else:
    manager.increase_speed(display.level, True)
```

If `game_won` is `False`, the game has not reached its final victory condition. The program coordinates with `manager.increase_speed(display.level, True)` to adjust traffic speed according to the player's level progression.

This creates a progressively challenging gameplay experience as the player advances through the levels.

**4. Screen refreshing and recurring execution**

```python
screen.update()
screen.ontimer(game_loop, 50)
```

When neither collision nor final victory terminates the current execution, the program reaches the normal screen-refresh operation.

`screen.update()` manually refreshes the screen to display the latest changes in player and traffic positions.

`screen.ontimer(game_loop, 50)` schedules the next execution of `game_loop()` after 50 milliseconds, allowing the gameplay process to continue.

The three possible execution outcomes are:

- Collision → display game-over results → refresh screen → stop.
- Final victory → update highest score → refresh screen → stop.
- Normal gameplay or continued progression → refresh screen → schedule the next game-loop execution.

### Program Entry Point

```python
if __name__ == "__main__":
    manager.manage_traffic()
    screen.ontimer(game_loop, 50)
    screen.exitonclick()
```

The `if __name__ == "__main__":` condition ensures that the following instructions execute when `turtlecrossmain.py` is run directly, rather than automatically executing when the module is imported elsewhere.

The main program coordinates three important operations:

1. `manager.manage_traffic()` initiates the traffic-spawning mechanism once. The `CarManager` is responsible for managing the spawning process and controlling the frequency of new cars.
2. `screen.ontimer(game_loop, 50)` schedules the initial game-loop execution after 50 milliseconds.
3. `screen.exitonclick()` keeps the Turtle graphics window open until the user clicks inside the window, allowing the program to close.

### Overall OOP Coordination

The main program coordinates the different objects while delegating their individual responsibilities to their respective classes.

```text
turtlecrossmain.py
       |
       v
manager.manage_traffic()
       |
       v
Start traffic spawning
       |
       v
screen.ontimer(game_loop, 50)
       |
       v
     ↻ game_loop()
       |
       +---- manager.move_car()
       |
       +---- manager.detect_collision(player)
       |          |
       |          +---- Collision?
       |                   |
       |                   v
       |          Update highest score
       |                   |
       |                   v
       |              Game over
       |                   |
       |                   v
       |             screen.update()
       |                   |
       |                 return
       |
       +---- player.turtle_win(display.level)
                  |
                  v
           display.eval_score(True)
                  |
             Final victory?
                /     \\
              Yes      No
               |        |
               v        v
       Update highest  Increase traffic
          score           speed
               |        |
               v        v
        screen.update()  screen.update()
               |        |
             return     |
                        v
              Schedule next loop
                        |
                        ↻
```

**Key OOP concept:** `game_loop()` coordinates the overall execution of the game, while `CarManager`, `Scoreboard` and `TurtleCrosser` encapsulate their respective responsibilities. This separation allows the main program to control gameplay without needing to manage every individual Turtle object's behaviour directly.
