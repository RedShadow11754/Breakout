from turtle import Turtle
class ScoreBoard(Turtle):
    def __init__(self,my_time=None):
        super().__init__()
        self.color("black")
        self.score = 0
        self.time = my_time
        self.hideturtle()
        self.penup()
        self.goto(0, 250)
        # self.update_score()
    def Highscore(self):
        self.clear()
        with open("data.txt") as my_data:
            self.highscore = float(my_data.read())
            print(self.highscore)
        if float(self.highscore) > 60:
            self.highscore = f"{round(self.highscore / 60,2)} minutes"
        else:
            self.highscore = f"{self.highscore} seconds"
        self.write(arg=f'''Best time: {self.highscore}''', move=False, align="center",
                   font=("Arial", 15, "normal"))

    def update_score(self,tim):
        x = False
        with open("data.txt") as my_data:
            if float(tim) < float(my_data.read()):
                x = True
        if x:
            with open('data.txt', 'w') as my_data:
                my_data.write(str(tim))
        with open("data.txt") as my_data:
            self.highscore = float(my_data.read())
            print(self.highscore)
        self.clear()
        if float(tim) > 60:
            tim = f"{tim/60} minutes"
        else:
            tim = f"{tim} seconds"
        if float(self.highscore) > 60:
            self.highscore = f"{self.highscore/60} minutes"
        else:
            self.highscore = f"{self.highscore} seconds"
        self.write(arg=f'''🎉 You Did It! 🎉
Level Cleared!
Time taken: {tim}
Best time: {self.highscore}''', move=False, align="center",
                   font=("Arial", 15, "normal"))
    def lose(self):
        self.clear()
        self.write(arg=f"Opps you lost...You’ll get ‘em next time!",
                   move=False, align="center",
                   font=("Arial", 15, "normal"))