#Q20. Calculate total runs of three players.
class Team:
    def __init__(self, name, runs):
        self.name = name
        self.runs = runs

p1 = Team("Virat", 80)
p2 = Team("Rohit", 60)
p3 = Team("Dhoni", 50)

total = p1.runs + p2.runs + p3.runs

print("Total Runs:", total)