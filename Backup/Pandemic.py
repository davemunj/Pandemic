import pandas as pd;
import openpyxl;
import random;

class Card:
    def __init__(self, city_number, virus_number):
        self.city_number = city_number
        self.virus_number = virus_number

    def printCard(self):
        print(f" City  = {str(self.city_number)} and Virus  = {str(self.virus_number)}")

class InfectionCard(Card):
    pass

class PlayerCard(Card):
    def __init__(self,city_number, virus_number):
        super().__init__(city_number, virus_number)
        is_epidemic = False
        is_action = False
    pass

class Deck:
    def __init__(self):
        self.CardsList = []
     
    def add_card(self, card):
        self.CardsList.append(card)
     
    def get_num_cards(self):
        return len(self.CardsList)

    def shuffle(self):
        import random
        a = self.get_num_cards()
        random.shuffle(self.CardsList)
        return

    def combine(self, deck_2):
        self.CardsList = self.CardsList + deck_2.CardsList

    def printCards(self):
        a = self.get_num_cards()
        for card in self.CardsList:
            card.printCard()
        print(f"xxxxxxxxxxxxxxxxxxxxxxx     {a} ,   xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

class InfectionDeck(Deck):
    def __init__(self):
        super().__init__()
        self.DiscardList = Deck()

    def setup(self):

        n = 12
        for i in range(n):
            for j in range(4):
                temp_card = InfectionCard(i + n * j, j)
                self.add_card(temp_card)
                
    def drawCard(self):
        card = self.CardsList.pop(-1)
        self.DiscardList.add_card(card)
        return card
    
    def drawBottomCard(self):
        card = self.CardsList.pop(0)
        self.DiscardList.add_card(card)
        return card
    
    def intensify(self):
        self.DiscardList.shuffle()
        print("shuffled discard pile")
       # self.DiscardList.printCards()
        self.CardsList = self.CardsList + self.DiscardList.CardsList
        self.DiscardList.CardsList.clear()
        
    def resilientPopulation(self,city):
        city_card_removed = False
        for card in self.DiscardList.CardsList:
            if card.city_number == city:
                self.DiscardList.CardsList.remove(card)
                city_card_removed = True
        if not city_card_removed:
            print("Selected city card not in discard pile. Please choose another city card")
            return False
        return True

class PlayerDeck(Deck):
    def __init__(self):
        super().__init__()
        self.DiscardList = Deck()
    def draw_card(self):
        card = self.CardsList.pop(-1)
        return card
    def create_deck(self):
         #create player cards
        n= 12
        for i in range(n):
            for j in range(4):
                temp_card = PlayerCard(i + n * j, j)
                self.add_card(temp_card)
            

        for i in range(5):
            temp_card = PlayerCard(999, i)
            temp_card.is_Action = True
            self.add_card(temp_card)

    def starting_deal(self, players):
        start_hand = 6 - len(players)
        for i in range(start_hand):
                for player in players:
                    player.hand.add_card(self.draw_card())

    def add_epidemic_cards(self, num_epidemic_cards):
        self.shuffle()
        cards_in_deck = self.get_num_cards()
        sub_deck_size = int(cards_in_deck/num_epidemic_cards)
        temp_deck = PlayerDeck();
        
        #split deck into smaller decks
        for i in range(num_epidemic_cards - 1):
            epidemic_card = PlayerCard(888,888)
            epidemic_card.is_epidemic = True
            temp_sub_deck = PlayerDeck()
            temp_sub_deck.CardsList = self.CardsList[0:sub_deck_size]
            temp_sub_deck.add_card(epidemic_card)
            temp_sub_deck.shuffle()
            #temp_sub_deck.printCards()
            temp_deck.combine(temp_sub_deck)
            del(self.CardsList[0:sub_deck_size])

        #for remaining sub_deck
        epidemic_card = PlayerCard(888,888)
        epidemic_card.is_epidemic = True
        temp_sub_deck = PlayerDeck()
        temp_sub_deck.CardsList = self.CardsList[0:]
        temp_sub_deck.add_card(epidemic_card)
        temp_sub_deck.shuffle()
        temp_deck.combine(temp_sub_deck)
        self.CardsList = temp_deck.CardsList
        #self.printCards()
        pass

class Player:
    def __init__(self, name):
        self.name = name;
        self.hand = Deck();

    def print_hand(self):
        print(f"Player : {self.name} \n")
        self.hand.printCards()

class City:
    def __init__(self, city_number, name):
        self.city_number = city_number;
        self.name = name;
        self.hand = [];
        self.virus_cubes = [0,0,0,0];
        self.connected_to_city = [999,999,999,999,999,999];
        self.has_reseach_station = False;

class Board:
    def __init__(self, path):
        self.path = path
        self.map = [];

    def populate(self):
        a = pd.read_excel(self.path, sheet_name="Map")
        for i in range(48):
            temp_city_num = a['City number'].loc[i]
            temp_city_name = a['Name'].loc[i]
            self.map.append(City(temp_city_num,temp_city_name))

            for j in range(6):
                if not(pd.isna(a['Connection ' + str(j+1)][i])):
                    self.map[i].connected_to_city[j] = a['Connection ' + str(j+1)][i];
                    #print(f" mapping {a['Connection ' + str(j+1)][i]}")
                else: self.map[i].connected_to_city[j] = 999

    def print_board(self):
        num_city = len(self.map)
        for i in range(num_city):
            print(f"Entry {self.map[i].name}  {self.map[i].city_number}  {self.map[i].connected_to_city[0]}")

#######################################################
#######################################################

### setup game:

# create cities
file = "Map.xlsx"
board = Board(file)
board.populate()
#board.print_board()


# enter players
players_input = input("Please enter two to four player names separated by space ")
player_names = str.split(players_input, " ")
num_players = len(player_names)
if num_players < 2 or num_players > 4:
    print( "incorrect number of players entered")
players = []

for i in range(num_players):
    temp_player = Player(player_names[i])
    players.append(temp_player)

# create player deck
num_epidemic_cards = input("Please enter number of epidemic cards, must be between 4 and 6 ")
playerDeck = PlayerDeck()
playerDeck.create_deck()
playerDeck.shuffle()
playerDeck.starting_deal(players)
playerDeck.add_epidemic_cards(int(num_epidemic_cards))
for player in players:
    player.print_hand()



# create infection deck
infectDeck = InfectionDeck()
infectDeck.setup()
infectDeck.shuffle()

# starting infections



### game play
# while loop (game not over)
#   player actions
#   draw and resolve player cards
#       epidemic cards
#   draw infection cards






