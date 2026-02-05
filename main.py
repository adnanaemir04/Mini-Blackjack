# BlackJack Game

import random

logo = r"""
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |_ | | _ _  _| | _  _ _  __| | __
| \  /|K /\  |     | '_ \| |/ ` |/ _| |/ / |/ ` |/ _| |/ /
|  \/ | /  \ |     | |) | | (| | (_|   <| | (| | (__|   < 
`-----| \  / |     |._/||\_,|\__||\\ |\_,|\_||\\\
      |  \/ K|                            _/ |                
      `------'                           |__/           
"""

print(logo)


def create_deck():
    deck1 = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4
    random.shuffle(deck1)
    return deck1


def draw_card(deck1):
    card = random.choice(deck1)
    return card


def print_hands(dealers_hand_local, players_hand_local):
    print("Dealers Hand : ", dealers_hand_local)
    print("Players Hand : ", players_hand_local)


def check_draw(dealer_hand_l, player_hand_l):
    if sum(dealer_hand_l) == sum(player_hand_l) and sum(player_hand_l) >= 16:
        print("It is a draw")


def over_21(hand):
    return sum(hand)


def check_As(hand):
    total = sum(hand)
    ace_count = hand.count(11)
    while total > 21 and ace_count > 0:
        total -= 10
        ace_count -= 1
        hand[hand.index(11)] = 1


def hit(hand):
    while True:
        hand.append(draw_card(deck))
        check_As(hand)
        print(hand, "\n", "Sum: ", sum(hand))
        if over_21(hand) > 21:
            print("Player busted...")
            break
        else:
            choose = input("Hit or Stand?: ")
            if choose.startswith("Stand") or choose.startswith("stand"):
                break
            else:
                continue


def dealers_game(dealers_hand, players_hand_l):
    while sum(dealers_hand) < 16:
        dealers_hand.append(draw_card(deck))
        check_As(dealers_hand)
        print(dealers_hand)

    check_As(dealers_hand)
    check_As(players_hand_l)
    dealer_total = sum(dealers_hand)
    player_total = sum(players_hand_l)

    if dealer_total > 21:
        print("Dealer Bust!... Player Wins!")
    elif dealer_total <= player_total and player_total < 21:
        print("Player Wins!")
    elif player_total == 21:
        check_draw(dealers_hand, players_hand_l)  # Düzeltildi
        print("BLACKJACK")  # Typo düzeltildi
    else:
        print("Dealer Wins!")


def blackjack(hand):
    if sum(hand) == 21:
        print("Blackjack!")  # Typo düzeltildi
        return True
    return False


deck = create_deck()

dealers_hand = [draw_card(deck), draw_card(deck)]
players_hand = [draw_card(deck), draw_card(deck)]

check_As(dealers_hand)
check_As(players_hand)

dealer_bj = blackjack(dealers_hand)
player_bj = blackjack(players_hand)

print_hands(dealers_hand, players_hand)

# Eğer birisi blackjack yaparsa oyun bitsin
if dealer_bj or player_bj:
    if dealer_bj and player_bj:
        print("Both have Blackjack! It's a draw!")
    elif player_bj:
        print("Player wins with Blackjack!")
    else:
        print("Dealer wins with Blackjack!")
else:
    while True:
        choose = input("Choose Hit,Split,Double or Stand: ")
        if choose.startswith("Hit") or choose.startswith("hit"):
            hit(players_hand)
            print_hands(dealers_hand, players_hand)
            dealers_game(dealers_hand, players_hand)
            break
        elif choose.startswith("Stand") or choose.startswith("stand"):
            print_hands(dealers_hand, players_hand)
            dealers_game(dealers_hand, players_hand)
            break
        elif choose.startswith("Double") or choose.startswith("double"):
            players_hand.append(draw_card(deck))
            check_As(players_hand)
            print_hands(dealers_hand, players_hand)
            dealers_game(dealers_hand, players_hand)
            break
        elif choose.startswith("Split") or choose.startswith("split"):
            if players_hand[0] == players_hand[1]:
                players_hand1 = [players_hand[0]]
                players_hand2 = [players_hand[1]]
                players_hand1.append(draw_card(deck))
                players_hand2.append(draw_card(deck))
                check_As(players_hand1)
                check_As(players_hand2)
                print("Hand 1 : ", players_hand1)
                print("Hand 2 : ", players_hand2)

                new_choose = input("Choose Hit or Stand for 1.Hand: ")
                if new_choose.startswith("Hit") or new_choose.startswith("hit"):
                    players_hand1.append(draw_card(deck))
                    check_As(players_hand1)  # Eklendi
                    print_hands(dealers_hand, players_hand1)
                    dealers_game(dealers_hand, players_hand1)
                else:
                    print_hands(dealers_hand, players_hand1)
                    dealers_game(dealers_hand, players_hand1)

                print("Hand 2: ", players_hand2)
                new_choose2 = input("Choose Hit or Stand for 2.Hand: ")
                if new_choose2.startswith("Hit") or new_choose2.startswith("hit"):
                    players_hand2.append(draw_card(deck))
                    check_As(players_hand2)  # Eklendi
                    print_hands(dealers_hand, players_hand2)
                    dealers_game(dealers_hand, players_hand2)
                elif new_choose2.startswith("Stand") or new_choose2.startswith("stand"):  # Düzeltildi
                    print_hands(dealers_hand, players_hand2)
                    dealers_game(dealers_hand, players_hand2)
                break
            else:
                print("You Can't Split!...")