import random


def toss():
    while True:
        you = input("Choose Heads (H) or Tails (T): ").strip().upper()
    
        if you in ['H', 'T']:
            break
        else:
            print("Invalid Choice. Please enter 'H' or 'T'.")
    
    toss_result = random.choice(['H', 'T'])
    
    if toss_result == 'H':
        print()
        print("The coin shows Head")

    else:
        print()
        print("The coin shows Tails")

    if you == toss_result:
        print()
        print("You won the toss!")

        return ('you', toss_result)
    
    else:
        print()
        print("Comp won the toss!")

        return ('comp', toss_result)
    

def choose_role(toss_winner):
    print()

    if toss_winner == 'you':
        while True:
            choice = input("do you want to score 'S' or defend 'D': ").strip().upper()

            if choice in ['S', 'D']:
                if choice == 'S':
                    print()
                    print("You choose to score first!")

                else:
                    print()
                    print("You choose to defend first!")
                
                return choice
            
            else: 
                print("Invalid choice. Please enter 'S' or 'D'.")
                print("\n")

    else:
        choice = random.choice(['S', 'D'])

        if choice == 'S':
            print()
            print("Comp choose to score first!")

        else:
            print()
            print("Comp choose to defend first!")
            
                
        return choice


def play(scorer, defender):
    score = 0

    print()
    print(f"{scorer.title()} will be scoring. {defender.title()} will be defending")
    
    print()

    print("Choose the number (0-9)")
    print()


    while True:
        try:
            if scorer == 'you':
                print()
                you = int(input("Score! \n"))

                if not 0 <= you <= 9:
                    print("Please choose a number between 0 and 9. ")
                    continue
                
                
                comp = random.randint(0, 9)

                print()
                print(f"Comp choose {comp}")
                print(f"You choose {you}")
                print()

                if you == comp:
                    print("Same number!!! Comp defended succesfully.")

                    print()
                    print(f"Your total score: {score}")
                    print()
                    
                    break

                else:
                    s = abs(you - comp)
                    score  += s 

                    print(f"You scored {s}")
                    print()
                    print(f"You scored till now {score}")

            else:
                comp = random.randint(0, 9)

                try:
                    print()
                    you = int(input("Defend! \n"))

                    if not 0 <= you <= 9:
                        print("Please choose a number between 0 and 9. ")
                        continue

                except ValueError:
                    print("Invalid input. Try again")
                    continue

                print()
                print(f"Comp choose {comp}")
                print(f"You choose {you}")
                print()
                
                if you == comp:
                    print("Same number!!! You defended succesfully.")

                    print()
                    print(f"Comp total score: {score}")
                    print()

                    break


                else:
                    s = abs(comp - you)
                    score += s
                    
                    print(f"Comp scored {s}")
                    print()
                    print(f"Comp scored till now {score}")

        except ValueError:
            print("Invalid input. Try again")


    return score



while True:
    print()

    play_game = input("Do you want to play the game (y/n): ").strip().lower()

    if play_game == 'y':
        print()

        print("Great let's start with the toss...\n")

        toss_winner, toss_result = toss()
        role = choose_role(toss_winner)

        if role == 'S':
            first_scorer = toss_winner
            second_scorer = 'comp' if toss_winner == 'you' else 'you'

        else:
            first_scorer = 'comp' if toss_winner == 'you' else 'you'
            second_scorer = toss_winner


        print()
        print("---First Round---")

        first_score = play(first_scorer, second_scorer)

        print()
        print(f"Now {second_scorer.title()} will score, and {first_scorer.title()} will defend.")
        
        print()
        print("---Second Round---")

        second_score = play(second_scorer, first_scorer)


        print("Game Over! Let's check the scores")

        print()
        print(f"{first_scorer.title()} Scored: {first_score}")
        print(f"{second_scorer.title()} Scored: {second_score}")
        print()

        if first_score > second_score:
            winner = first_scorer
            print("You win the game!" if winner == 'you' else f"{winner.title()} wins the game!")

        elif second_score > first_score:
            winner = second_scorer
            print("You win the game!" if winner == 'you' else f"{winner.title()} wins the game!")

        else:
            print("It's a tie!")

    elif play_game == 'n':
        print()
        print("Alright, maybe next time.")

        print()

        print("Have a nice day!")
        print()

        break

    else:
        print("Please answer with 'y' or 'n'.")
        print()

    

