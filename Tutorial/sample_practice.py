# Goal
#
# Start with a score of 0.
#
# Add points when the player scores.
#
# Reset the score when the game restarts.

# class player():
#     def __init__(self,name):
#         self.name = name
#         self.score = 0
#
#     def add_points(self,points):
#         self.score += points
#         print(f"{self.name} got {points}......his total score is {self.score}")
#     def reset(self):
#         self.score = 0

# player_name = player("messi")
# player_name.add_points(20)
# player_name.add_points(30)
# player_name.reset()
# player_name.add_points(20)



class player():
    def __init__(self,name):
        self.name = name
        self.score = 0


    def addgoal(self,goals):
        self.score += goals
        print(f"{self.name} hit a {(goals)}......his total goal is {self.score}")

    def reset(self):
        self.score = 0


player_name = player("messi")
player_name.addgoal(5)
player_name.addgoal(50)
player_name.reset()
player_name.addgoal(1)




