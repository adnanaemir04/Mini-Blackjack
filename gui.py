import tkinter as tk
from tkinter import messagebox
import random


class BlackjackGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎰 Blackjack Casino")
        self.root.geometry("1000x650")
        self.root.configure(bg="#1a1a1a")

        # Game variables
        self.deck = []
        self.dealers_hand = []
        self.players_hands = [[]]  # Now supports multiple hands for split
        self.current_hand_index = 0
        self.game_over = False
        self.balance = 1000
        self.current_bet = 0
        self.split_bet = 0
        self.dealer_card_widgets = []
        self.player_card_widgets = [[]]
        self.is_split = False

        self.setup_ui()

    def setup_ui(self):
        # Top bar with balance
        top_frame = tk.Frame(self.root, bg="#cc0000", height=60)
        top_frame.pack(fill=tk.X, pady=(0, 5))

        self.balance_label = tk.Label(top_frame, text=f"💰 Balance: ${self.balance}",
                                      font=("Arial", 18, "bold"),
                                      fg="#000000", bg="#cc0000")
        self.balance_label.pack(pady=15)

        # Title
        title = tk.Label(self.root, text="♠️ BLACKJACK ♥️",
                         font=("Arial", 28, "bold"),
                         fg="#cc0000", bg="#1a1a1a")
        title.pack(pady=5)

        # Main game area
        game_frame = tk.Frame(self.root, bg="#1a1a1a")
        game_frame.pack(expand=True, fill=tk.BOTH, padx=15)

        # Dealer section
        dealer_section = tk.Frame(game_frame, bg="#2b2b2b", relief=tk.RAISED, borderwidth=2)
        dealer_section.pack(pady=10, fill=tk.X)

        tk.Label(dealer_section, text="🎩 DEALER",
                 font=("Arial", 16, "bold"),
                 fg="#000000", bg="#2b2b2b").pack(pady=3)

        self.dealer_score_label = tk.Label(dealer_section, text="",
                                           font=("Arial", 14, "bold"),
                                           fg="#000000", bg="#2b2b2b")
        self.dealer_score_label.pack(pady=3)

        self.dealer_cards_frame = tk.Frame(dealer_section, bg="#2b2b2b")
        self.dealer_cards_frame.pack(pady=10)

        # Player section container (for split hands)
        self.player_container = tk.Frame(game_frame, bg="#1a1a1a")
        self.player_container.pack(pady=10)

        # Initial player section
        self.player_sections = []
        self.player_score_labels = []
        self.player_cards_frames = []
        self.create_player_section(0)

        # Message label
        self.message_label = tk.Label(self.root, text="",
                                      font=("Arial", 15, "bold"),
                                      fg="#ffffff", bg="#1a1a1a")
        self.message_label.pack(pady=8)

        # Betting section
        bet_frame = tk.Frame(self.root, bg="#2b2b2b", height=100)
        bet_frame.pack(fill=tk.X, pady=5)

        tk.Label(bet_frame, text="💵 Place Your Bet:",
                 font=("Arial", 14, "bold"),
                 fg="#000000", bg="#2b2b2b").pack(pady=3)

        bet_buttons_frame = tk.Frame(bet_frame, bg="#2b2b2b")
        bet_buttons_frame.pack(pady=3)

        bet_amounts = [10, 25, 50, 100, 250]
        for amount in bet_amounts:
            btn = tk.Button(bet_buttons_frame, text=f"${amount}",
                            font=("Arial", 11, "bold"),
                            bg="#cc0000", fg="#000000",
                            activebackground="#990000",
                            width=6, height=1,
                            command=lambda a=amount: self.place_bet(a))
            btn.pack(side=tk.LEFT, padx=4)

        self.bet_label = tk.Label(bet_frame, text="Current Bet: $0",
                                  font=("Arial", 13, "bold"),
                                  fg="#000000", bg="#2b2b2b")
        self.bet_label.pack(pady=3)

        # Action buttons
        button_frame = tk.Frame(self.root, bg="#1a1a1a")
        button_frame.pack(pady=8)

        self.deal_button = tk.Button(button_frame, text="🎴 DEAL",
                                     font=("Arial", 11, "bold"),
                                     bg="#000000", fg="black",
                                     activebackground="#333333",
                                     width=9, height=2,
                                     command=self.deal_cards)
        self.deal_button.grid(row=0, column=0, padx=4)

        self.hit_button = tk.Button(button_frame, text="👊 HIT",
                                    font=("Arial", 11, "bold"),
                                    bg="#cc0000", fg="black",
                                    activebackground="#990000",
                                    width=9, height=2,
                                    command=self.hit,
                                    state=tk.DISABLED)
        self.hit_button.grid(row=0, column=1, padx=4)

        self.stand_button = tk.Button(button_frame, text="✋ STAND",
                                      font=("Arial", 11, "bold"),
                                      bg="#000000", fg="black",
                                      activebackground="#333333",
                                      width=9, height=2,
                                      command=self.stand,
                                      state=tk.DISABLED)
        self.stand_button.grid(row=0, column=2, padx=4)

        self.double_button = tk.Button(button_frame, text="⚡ DOUBLE",
                                       font=("Arial", 11, "bold"),
                                       bg="#cc0000", fg="black",
                                       activebackground="#990000",
                                       width=9, height=2,
                                       command=self.double,
                                       state=tk.DISABLED)
        self.double_button.grid(row=0, column=3, padx=4)

        self.split_button = tk.Button(button_frame, text="✂️ SPLIT",
                                      font=("Arial", 11, "bold"),
                                      bg="#000000", fg="black",
                                      activebackground="#333333",
                                      width=9, height=2,
                                      command=self.split,
                                      state=tk.DISABLED)
        self.split_button.grid(row=0, column=4, padx=4)

    def create_player_section(self, index):
        """Create a player section for split hands"""
        player_section = tk.Frame(self.player_container, bg="#2b2b2b",
                                  relief=tk.RAISED, borderwidth=2)
        player_section.pack(side=tk.LEFT, padx=8, fill=tk.BOTH, expand=True)

        hand_title = "🎮 YOUR HAND" if index == 0 else f"🎮 HAND {index + 1}"
        tk.Label(player_section, text=hand_title,
                 font=("Arial", 16, "bold"),
                 fg="#000000", bg="#2b2b2b").pack(pady=3)

        score_label = tk.Label(player_section, text="",
                               font=("Arial", 14, "bold"),
                               fg="#000000", bg="#2b2b2b")
        score_label.pack(pady=3)

        cards_frame = tk.Frame(player_section, bg="#2b2b2b")
        cards_frame.pack(pady=10)

        self.player_sections.append(player_section)
        self.player_score_labels.append(score_label)
        self.player_cards_frames.append(cards_frame)

    def create_card(self, parent, value, suit, hidden=False):
        """Create a visual card widget"""
        card_frame = tk.Frame(parent, bg="white", width=70, height=100,
                              relief=tk.RAISED, borderwidth=3)
        card_frame.pack_propagate(False)

        if hidden:
            card_frame.config(bg="#cc0000", borderwidth=3)
            tk.Label(card_frame, text="🂠",
                     font=("Arial", 45),
                     bg="#cc0000", fg="white").pack(expand=True)
        else:
            # Determine card color
            color = "#cc0000" if suit in ['♥️', '♦️'] else "#000000"

            # Card value display
            if value == 11:
                display = "A"
            elif value == 10:
                display = random.choice(["J", "Q", "K"])
            else:
                display = str(value)

            # Top left corner
            tk.Label(card_frame, text=f"{display}\n{suit}",
                     font=("Arial", 12, "bold"),
                     fg=color, bg="white",
                     justify=tk.LEFT).place(x=4, y=4)

            # Center
            tk.Label(card_frame, text=suit,
                     font=("Arial", 32),
                     fg=color, bg="white").pack(expand=True)

            # Bottom right corner
            tk.Label(card_frame, text=f"{suit}\n{display}",
                     font=("Arial", 12, "bold"),
                     fg=color, bg="white",
                     justify=tk.RIGHT).place(x=40, y=62)

        return card_frame

    def create_deck(self):
        deck = []
        for _ in range(4):
            deck.extend([2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11])
        random.shuffle(deck)
        return deck

    def draw_card(self):
        if len(self.deck) == 0:
            self.deck = self.create_deck()
        return self.deck.pop()

    def check_aces(self, hand):
        total = sum(hand)
        ace_count = hand.count(11)
        while total > 21 and ace_count > 0:
            total -= 10
            ace_count -= 1
            hand[hand.index(11)] = 1
        return total

    def get_suit(self):
        return random.choice(['♠️', '♥️', '♣️', '♦️'])

    def place_bet(self, amount):
        if self.balance >= amount:
            self.current_bet = amount
            self.bet_label.config(text=f"Current Bet: ${self.current_bet}")
            self.deal_button.config(state=tk.NORMAL)
        else:
            messagebox.showwarning("Insufficient Funds",
                                   "You don't have enough balance for this bet!")

    def deal_cards(self):
        if self.current_bet == 0:
            messagebox.showwarning("No Bet", "Please place a bet first!")
            return

        # Reset for new game
        self.is_split = False
        self.current_hand_index = 0
        self.split_bet = 0

        # Clear extra split sections
        while len(self.player_sections) > 1:
            self.player_sections[-1].destroy()
            self.player_sections.pop()
            self.player_score_labels.pop()
            self.player_cards_frames.pop()

        # Deduct bet from balance
        self.balance -= self.current_bet
        self.balance_label.config(text=f"💰 Balance: ${self.balance}")

        # Clear previous cards
        for widget in self.dealer_card_widgets:
            widget.destroy()
        for hand_widgets in self.player_card_widgets:
            for widget in hand_widgets:
                widget.destroy()

        self.dealer_card_widgets = []
        self.player_card_widgets = [[]]

        # Reset game
        self.deck = self.create_deck()
        self.dealers_hand = [self.draw_card(), self.draw_card()]
        self.players_hands = [[self.draw_card(), self.draw_card()]]
        self.game_over = False
        self.message_label.config(text="")

        # Deal cards with animation
        self.animate_deal()

        # Enable action buttons
        self.hit_button.config(state=tk.NORMAL)
        self.stand_button.config(state=tk.NORMAL)
        self.double_button.config(state=tk.NORMAL if self.balance >= self.current_bet else tk.DISABLED)
        self.deal_button.config(state=tk.DISABLED)

        # Check if split is available
        self.root.after(1000, self.check_split_available)

    def check_split_available(self):
        """Check if player can split their hand"""
        if len(self.players_hands[0]) == 2:
            card1 = self.players_hands[0][0]
            card2 = self.players_hands[0][1]
            # Both cards have same value (treat all 10s as equal)
            value1 = 10 if card1 == 10 else card1
            value2 = 10 if card2 == 10 else card2

            if value1 == value2 and self.balance >= self.current_bet:
                self.split_button.config(state=tk.NORMAL)
            else:
                self.split_button.config(state=tk.DISABLED)

    def split(self):
        """Split the hand into two hands"""
        if self.is_split or len(self.players_hands[0]) != 2:
            return

        # Deduct additional bet
        self.balance -= self.current_bet
        self.split_bet = self.current_bet
        self.balance_label.config(text=f"💰 Balance: ${self.balance}")

        self.is_split = True
        self.split_button.config(state=tk.DISABLED)
        self.double_button.config(state=tk.DISABLED)  # Can't double after split

        # Create second hand
        second_card = self.players_hands[0].pop()
        self.players_hands.append([second_card])
        self.player_card_widgets.append([])

        # Create second player section
        self.create_player_section(1)

        # Remove second card from first hand display
        self.player_card_widgets[0][-1].destroy()
        self.player_card_widgets[0].pop()

        # Add new card to each hand
        self.root.after(300, lambda: self.add_split_card(0))
        self.root.after(600, lambda: self.add_split_card(1))

        # Highlight current hand
        self.root.after(900, lambda: self.highlight_current_hand())

    def add_split_card(self, hand_index):
        """Add a card to a split hand"""
        new_card = self.draw_card()
        self.players_hands[hand_index].append(new_card)

        card = self.create_card(self.player_cards_frames[hand_index],
                                new_card, self.get_suit())
        card.pack(side=tk.LEFT, padx=4)
        self.player_card_widgets[hand_index].append(card)

        self.update_scores()

    def highlight_current_hand(self):
        """Highlight the current active hand"""
        for i, section in enumerate(self.player_sections):
            if i == self.current_hand_index:
                section.config(bg="#cc0000", borderwidth=4)
                # Update all labels in this section
                for child in section.winfo_children():
                    if isinstance(child, tk.Label):
                        child.config(bg="#cc0000")
                    elif isinstance(child, tk.Frame):
                        child.config(bg="#cc0000")
            else:
                section.config(bg="#2b2b2b", borderwidth=2)
                for child in section.winfo_children():
                    if isinstance(child, tk.Label):
                        child.config(bg="#2b2b2b")
                    elif isinstance(child, tk.Frame):
                        child.config(bg="#2b2b2b")

    def animate_deal(self):
        """Animate dealing cards"""
        self.root.after(100, lambda: self.add_player_card(0, 0))
        self.root.after(300, lambda: self.add_dealer_card(0, hidden=True))
        self.root.after(500, lambda: self.add_player_card(0, 1))
        self.root.after(700, lambda: self.add_dealer_card(1, hidden=False))
        self.root.after(900, self.check_initial_blackjack)

    def add_player_card(self, hand_index, card_index):
        if card_index < len(self.players_hands[hand_index]):
            card = self.create_card(self.player_cards_frames[hand_index],
                                    self.players_hands[hand_index][card_index],
                                    self.get_suit())
            card.pack(side=tk.LEFT, padx=4)
            self.player_card_widgets[hand_index].append(card)
            self.update_scores()

    def add_dealer_card(self, index, hidden=False):
        if index < len(self.dealers_hand):
            card = self.create_card(self.dealer_cards_frame,
                                    self.dealers_hand[index],
                                    self.get_suit(),
                                    hidden=hidden)
            card.pack(side=tk.LEFT, padx=4)
            self.dealer_card_widgets.append(card)
            if not hidden or index > 0:
                self.update_scores()

    def update_scores(self):
        # Update player scores
        for i, hand in enumerate(self.players_hands):
            if i < len(self.player_score_labels):
                player_total = self.check_aces(hand[:])
                self.player_score_labels[i].config(text=f"Score: {player_total}")

        # Update dealer score
        if not self.game_over and len(self.dealer_card_widgets) > 0:
            visible_total = self.dealers_hand[1] if len(self.dealers_hand) > 1 else 0
            self.dealer_score_label.config(text=f"Score: {visible_total} + ?")
        else:
            dealer_total = self.check_aces(self.dealers_hand[:])
            self.dealer_score_label.config(text=f"Score: {dealer_total}")

    def check_initial_blackjack(self):
        player_total = sum(self.players_hands[0])
        if player_total == 21 and not self.is_split:
            self.message_label.config(text="🎉 BLACKJACK! YOU WIN! 🎉", fg="#00ff00")
            self.balance += int(self.current_bet * 2.5)
            self.end_game()

    def hit(self):
        if self.game_over:
            return

        current_hand = self.players_hands[self.current_hand_index]
        new_card = self.draw_card()
        current_hand.append(new_card)

        card = self.create_card(self.player_cards_frames[self.current_hand_index],
                                new_card, self.get_suit())
        card.pack(side=tk.LEFT, padx=4)
        self.player_card_widgets[self.current_hand_index].append(card)

        player_total = self.check_aces(current_hand[:])
        self.update_scores()

        if player_total > 21:
            if self.is_split and self.current_hand_index == 0:
                # Move to next hand
                self.message_label.config(text="💥 Hand 1 BUST! Moving to Hand 2...", fg="#ff4444")
                self.root.after(1500, self.next_split_hand)
            else:
                self.message_label.config(text="💥 BUST! YOU LOSE! 💥", fg="#ff4444")
                self.end_game()

        # Disable split and double after first hit
        self.split_button.config(state=tk.DISABLED)
        self.double_button.config(state=tk.DISABLED)

    def stand(self):
        if self.game_over:
            return

        if self.is_split and self.current_hand_index == 0:
            self.next_split_hand()
        else:
            self.dealers_turn()

    def next_split_hand(self):
        """Move to the next split hand"""
        self.current_hand_index = 1
        self.highlight_current_hand()

        # Check if second hand already busted
        if self.check_aces(self.players_hands[1][:]) > 21:
            self.message_label.config(text="💥 Both Hands BUST! YOU LOSE! 💥", fg="#ff4444")
            self.end_game()

    def double(self):
        if self.game_over or self.balance < self.current_bet:
            return

        self.balance -= self.current_bet
        self.current_bet *= 2
        self.balance_label.config(text=f"💰 Balance: ${self.balance}")
        self.bet_label.config(text=f"Current Bet: ${self.current_bet}")

        current_hand = self.players_hands[self.current_hand_index]
        new_card = self.draw_card()
        current_hand.append(new_card)

        card = self.create_card(self.player_cards_frames[self.current_hand_index],
                                new_card, self.get_suit())
        card.pack(side=tk.LEFT, padx=4)
        self.player_card_widgets[self.current_hand_index].append(card)

        player_total = self.check_aces(current_hand[:])
        self.update_scores()

        if player_total > 21:
            self.message_label.config(text="💥 BUST! YOU LOSE! 💥", fg="#ff4444")
            self.end_game()
        else:
            if self.is_split and self.current_hand_index == 0:
                self.next_split_hand()
            else:
                self.dealers_turn()

    def dealers_turn(self):
        # Reveal hidden card
        if len(self.dealer_card_widgets) > 0:
            self.dealer_card_widgets[0].destroy()
            card = self.create_card(self.dealer_cards_frame,
                                    self.dealers_hand[0],
                                    self.get_suit(),
                                    hidden=False)
            card.pack(side=tk.LEFT, padx=4)
            self.dealer_card_widgets[0] = card

        self.update_scores()
        self.root.update()

        def draw_next():
            dealer_total = self.check_aces(self.dealers_hand[:])
            if dealer_total < 17:
                new_card = self.draw_card()
                self.dealers_hand.append(new_card)

                card = self.create_card(self.dealer_cards_frame, new_card, self.get_suit())
                card.pack(side=tk.LEFT, padx=4)
                self.dealer_card_widgets.append(card)

                self.update_scores()
                self.root.update()
                self.root.after(800, draw_next)
            else:
                self.root.after(500, self.determine_winner)

        self.root.after(800, draw_next)

    def determine_winner(self):
        dealer_total = self.check_aces(self.dealers_hand[:])

        total_winnings = 0
        results = []

        for i, hand in enumerate(self.players_hands):
            player_total = self.check_aces(hand[:])
            hand_bet = self.current_bet if i == 0 else self.split_bet

            if player_total > 21:
                results.append(f"Hand {i + 1}: BUST")
            elif dealer_total > 21:
                results.append(f"Hand {i + 1}: WIN")
                total_winnings += hand_bet * 2
            elif dealer_total > player_total:
                results.append(f"Hand {i + 1}: LOSE")
            elif dealer_total < player_total:
                results.append(f"Hand {i + 1}: WIN")
                total_winnings += hand_bet * 2
            else:
                results.append(f"Hand {i + 1}: PUSH")
                total_winnings += hand_bet

        if not self.is_split:
            # Single hand game
            player_total = self.check_aces(self.players_hands[0][:])
            if dealer_total > 21:
                self.message_label.config(text="🎊 DEALER BUST! YOU WIN! 🎊", fg="#00ff00")
                self.balance += self.current_bet * 2
            elif dealer_total > player_total:
                self.message_label.config(text="😞 DEALER WINS!", fg="#ff4444")
            elif dealer_total < player_total:
                self.message_label.config(text="🎉 YOU WIN! 🎉", fg="#00ff00")
                self.balance += self.current_bet * 2
            else:
                self.message_label.config(text="🤝 PUSH! IT'S A TIE!", fg="#ffff00")
                self.balance += self.current_bet
        else:
            # Split hand results
            self.balance += total_winnings
            result_text = " | ".join(results)
            if total_winnings > (self.current_bet + self.split_bet):
                self.message_label.config(text=f"🎉 {result_text}", fg="#00ff00")
            elif total_winnings == (self.current_bet + self.split_bet):
                self.message_label.config(text=f"🤝 {result_text}", fg="#ffff00")
            else:
                self.message_label.config(text=f"😞 {result_text}", fg="#ff4444")

        self.end_game()

    def end_game(self):
        self.game_over = True
        self.update_scores()
        self.balance_label.config(text=f"💰 Balance: ${self.balance}")

        # Reset hand highlights
        for section in self.player_sections:
            section.config(bg="#2b2b2b", borderwidth=2)
            for child in section.winfo_children():
                if isinstance(child, tk.Label):
                    child.config(bg="#2b2b2b")
                elif isinstance(child, tk.Frame):
                    child.config(bg="#2b2b2b")

        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)
        self.double_button.config(state=tk.DISABLED)
        self.split_button.config(state=tk.DISABLED)

        self.current_bet = 0
        self.bet_label.config(text="Current Bet: $0")

        if self.balance > 0:
            self.deal_button.config(state=tk.DISABLED)
        else:
            messagebox.showinfo("Game Over", "You're out of money! Restarting with $1000")
            self.balance = 1000
            self.balance_label.config(text=f"💰 Balance: ${self.balance}")


if __name__ == "__main__":
    root = tk.Tk()
    game = BlackjackGUI(root)
    root.mainloop()