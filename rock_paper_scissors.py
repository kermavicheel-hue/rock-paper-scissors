import random

player = input("Select Rock, Paper, or Scissor :").lower()
computer = random.choice(["Rock", "Paper", "Scissor"]).lower()
print(f"Computer selected: {computer}")
if player == "rock" and computer == "paper":
	print("Computer won!")
elif player == "paper" and computer == "scissor":
	print("Computer won!")
elif player == "scissor" and computer == "rock":
	print("Computer won!")
elif player == computer:
	print("Tie")
else:
	print("Player won!")
