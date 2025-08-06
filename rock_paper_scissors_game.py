import random
your_score=0;
comp_score=0;
print("Rock, Paper, or Scissors Game");
def game():
 global comp_score, your_score;
 choices=("r","p","s");
 value = input("Rock, paper, or scissors? (r/p/s): ").lower()
 comp_val = random.choice(choices);
 if value == comp_val:
  print("Draw!");
 elif value == "r" and comp_val == "p":
  print("Your value 'rock'");
  print("Computer value 'paper'");
  print("You lose");
  comp_score+=1;
 elif value == "r" and comp_val == "s":
  print("Your value 'rock'");
  print("Computer value 'scissors'");
  print("You win");
  your_score+=1;
 elif value == "p" and comp_val == "s":
  print("Your value 'paper'");
  print("Computer value 'scissors'");
  print("You lose");
  comp_score+=1;
 elif value == "p" and comp_val == "r":
  print("Your value 'paper'");
  print("Computer value 'rock'");
  print("You win");
  your_score+=1;
 elif value == "s" and comp_val == "r":
  print("Your value 'scissors'");
  print("Computer value 'rock'");
  print("You lose");
  comp_score+=1;
 elif value == "s" and comp_val == "p":
  print("Your value 'scissors'");
  print("Computer value 'paper'");
  print("You win");
  your_score+=1;
 else:
  print("Invalid input");
def main():
 game()
 while True:
  again = input("Do you want to play again? (y/n)").lower();
  if again == "y":
   game()
  elif again == "n":
   print("Thanks for playing.");
   print("Your score",your_score);
   print("Computer score",comp_score);
   break;
  else:
   print("Invalid input");
   print("Your score",your_score);
   print("Computer score",comp_score);
   break;

main()