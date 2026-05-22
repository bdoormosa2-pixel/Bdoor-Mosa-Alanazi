user1 = input("Choose: 'rock', 'paper' , 'scissors' : ")
user2 = input("Choose: 'rock', 'paper' , 'scissors' : ")
"rock" 
"paper" 
"scissors"
if user1 == "rock":
    if user2 == "rock":
        print("Tie")
    elif user2 == "scissors":
        print("Player 1 wins")
    else:
        print("Player 2 wins")
if user1 == "paper":
    if user2 == "paper":
        print("Tie")
    elif user2 == "rock":
        print("Player 1 wins")
    else:
        print("Player 2 wins")
if user1 == "scissors":
    if user2 == "scissors":
         print("Tie")
    elif user2 == "paper":
         print("Player 1 wins")
    else:
        print("Player 2 wins")
else:
    print("Error")


