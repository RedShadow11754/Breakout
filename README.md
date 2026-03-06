## Turtle Breakout Game 🎮

A simple yet fun Breakout-style game built using Python's turtle module.
Bounce the ball with your paddle, break all the bricks, and aim for the best time!

---

# Demos and Screenshots

Demo GIF:
![Demo](demo/breakout_demo.gif)

Screenshots:
![Somebody's lost here](demo/breakout1.png)

---

# 🚀 How to Play

- Use Arrow Keys → Move the paddle left/right.
- Or Mouse Drag → Click and drag the paddle for smoother control.
- Bounce the ball to break all the bricks.
- Don’t let the ball fall below the paddle, you have 5 chances.
- Aim to clear all bricks as fast as possible for a high score!

---

# 🎯 Features

- Multiple Paddle Controls: Arrow keys + Mouse drag support.
- Dynamic Brick Layouts: 3 rows of bricks with adjustable spacing.
- Scoreboard: Tracks your completion time and high score.
- Chance Limit: 5 misses before the game ends.
- Smooth Collision Logic: Paddle and bricks respond realistically to ball hits.
- Clean UI: Turtle graphics with easy-to-read messages.

---

# 🛠 Installation & Requirements

- Python 3.x
- turtle module (built-in)

No external libraries required.

Run the game:
python main.py

---

# 📝 File Structure

.
├── main.py         Main game loop
├── bricks.py       Brick class
├── paddle.py       Paddle class
├── ball.py         Ball class
├── scoreboard.py   Scoreboard / time tracking
├── data.txt        Stores high scores
└── README.py       This README in Python string

---

# 🎨 Customization

- Background Color: Change in main.py
  screen.bgcolor("#2B2828")  # Hex color supported

- Paddle Count / Layout: Adjust in main.py
  for i in range(11):
      paddle = Paddle(12 - (7*i))
      paddles.append(paddle)

- Brick Rows & Spacing: Change number of rows or spacing
  def create_x_bricks():
      h = -610
      for i in range(15):
          b = Bricks(h)
          xbricks.append(b)
          h += 85

---

# 🎮 Gameplay Logic

- Ball moves continuously and bounces off walls and paddle.
- Hitting a brick removes it and bounces the ball.
- Game ends when:
  - All bricks are cleared → Shows completion time.
  - 5 misses → Game over message.

---

# 💡 Tips for Players

- Use mouse drag for precise paddle control.
- Focus on breaking bricks closest to the ball first.
- Try to beat your own high score!

---

# 📌 License

This project is open-source. Feel free to modify and use it for learning or personal projects.
