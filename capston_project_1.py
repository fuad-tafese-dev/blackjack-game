import random
from black_jack_art import logo
ask_to_play = input("Do you want to play a game of Blackjack type 'y' or 'n': ")
def blackjack():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    player_first_random_choice = [random.choice(cards), random.choice(cards)]
    dealer_first_random_choice = [random.choice(cards), random.choice(cards)]
    total_player_card = player_first_random_choice[0] + player_first_random_choice[1]
    total_dealer_card = dealer_first_random_choice[0] + dealer_first_random_choice[1]
    if ask_to_play == 'y':
        #clear()
        print(logo)
        print(f"  Your cards:{player_first_random_choice} current score:{total_player_card}")
        print(f"  Dealers first cards :{dealer_first_random_choice[0]}")
        if total_dealer_card == 21:
            print(f" Dealers card :{dealer_first_random_choice} current score:{total_dealer_card}")
            print("  Dealer got black jack Dealers win you lose 😤")
        elif (total_player_card == 21) and (total_dealer_card != 21):
            print(f"  Your card:{player_first_random_choice} current score:{total_player_card}")
            print("   You got black jack You win 😃")
        else:
            continu_asking = True
            while continu_asking:
                ask_again = input("Type 'y' to get another card, type 'n' to pass: ")
                if ask_again == 'y':
                    new_player_card = random.choice(cards)
                    #print(f"Your new add card is {new_player_card}")
                    player_first_random_choice.append(new_player_card)
                    if (new_player_card == 11) and ((total_player_card + new_player_card) > 21):
                        new_player_card = 1
                    total_player_card += new_player_card
                    print(f"  Your cards:{player_first_random_choice} current score:{total_player_card}")
                    print(f"  Dealers first cards :{dealer_first_random_choice[0]}")
                    if total_player_card >= 22:
                        continu_asking = False
                elif ask_again == 'n':
                    continu_asking = False
            #print(f"Dealers first card :{dealer_first_random_choice} current score:{total_dealer_card}")
            if total_dealer_card <= 17:
                for card in cards:
                    new_dealer_card = random.choice(cards)
                    dealer_first_random_choice.append(new_dealer_card)
                    if (new_dealer_card == 11) and ((total_dealer_card + new_dealer_card) > 21):
                        new_dealer_card = 1
                    total_dealer_card += new_dealer_card
                    if total_dealer_card > 17:
                        break

                #print(f"dealers cards:{dealer_first_random_choice} dealer score:{total_dealer_card}")

            if total_player_card > 21:
                print(f" Your final cards:{player_first_random_choice} final score score:{total_player_card}")
                print("Over flow you lose 😤")
            elif (total_dealer_card > total_player_card) and (total_dealer_card <= 21 and total_player_card < 21):
                print(f"  Your final cards:{player_first_random_choice} final score:{total_player_card}")
                print(f"  dealers final cards:{dealer_first_random_choice} final score:{total_dealer_card}")
                print("You lose dealer win 😤")
            elif (total_player_card > total_dealer_card) and (total_player_card <= 21 and total_dealer_card < 21):
                print(f"  Your final cards:{player_first_random_choice} final score:{total_player_card}")
                print(f"  dealers final cards:{dealer_first_random_choice} final score:{total_dealer_card}")
                print("You win 😃")
            elif total_player_card == total_dealer_card:
                print(f"  Your final cards:{player_first_random_choice} final score:{total_player_card}")
                print(f"  dealers final cards:{dealer_first_random_choice} final score:{total_dealer_card}")
                print("drown 😎")
            elif (total_player_card <= 21) and (total_dealer_card > 21):
                print(f"  Your final cards:{player_first_random_choice} final score:{total_player_card}")
                print(f"  dealers final cards:{dealer_first_random_choice} final score:{total_dealer_card}")
                print("You win 😃")

        want_play_again = input("Do want to play again? type 'y' or 'n': ")
        if want_play_again == 'y':
            blackjack()
        elif want_play_again == 'n':
            print("Good by")
        else:
            print("Invalid input")
    elif ask_to_play == 'n':
        print("Good by")
    else:
        print("Invalid input")


blackjack()





