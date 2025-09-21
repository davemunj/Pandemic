import pandas as pd
import openpyxl
import random

class Card:
    def __init__(self, type, city_number, virus_number, action_number = 0):
        self.type = type #can be Player of Infection'
        self.city_number = city_number
        self.virus_number = virus_number
        self.is_epidemic = False
        self.is_action = False
        self.action_number = action_number

    def printCard(self):
        if(self.is_action):
            print(f" Type:{str(self.type)}  Action card:{str(self.action_number)} ")
        else:
            print(f" Type:{str(self.type)}  City:{str(self.city_number)}  Virus:{str(self.virus_number)}")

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
        self.DiscardDeck = Deck()

    def draw_card(self):
        card = self.CardsList.pop(-1)
        self.DiscardDeck.add_card(card)
        return card

    def draw_bottom_card(self):
        card = self.CardsList.pop(0)
        self.DiscardDeck.add_card(card)
        return card

    def setup(self):
        n = 12
        for i in range(n):
            for j in range(4):
                temp_card = Card("Infection",i + n * j, j)
                self.add_card(temp_card)

    def intensify(self):
        self.DiscardDeck.shuffle()
        print("shuffled discard pile")
       # self.DiscardDeck.printCards()
        self.CardsList = self.CardsList + self.DiscardDeck.CardsList
        self.DiscardDeck.CardsList.clear()
        
    def resilientPopulation(self,city):
        city_card_removed = False
        for card in self.DiscardDeck.CardsList:
            if card.city_number == city:
                self.DiscardDeck.CardsList.remove(card)
                city_card_removed = True
        if not city_card_removed:
            print("Selected city card not in discard pile. Please choose another city card")
            return False
        return True

class PlayerDeck(Deck):
    def __init__(self):
        super().__init__()
        self.DiscardDeck = Deck()

    def draw_card(self):
        card = self.CardsList.pop(-1)
        self.DiscardDeck.add_card(card)
        return card

    def create_deck(self):
         #create player cards
        n= 12
        for i in range(n):
            for j in range(4):
                temp_card = Card("Player", i + n * j, j)
                self.add_card(temp_card)
            

        for i in range(5):
            temp_card = Card("Player", 999,999, i)
            temp_card.is_action = True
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
        temp_deck = PlayerDeck()
        
        #split deck into smaller decks
        for i in range(num_epidemic_cards - 1):
            epidemic_card = Card("Player", 888,888)
            epidemic_card.is_epidemic = True
            temp_sub_deck = PlayerDeck()
            temp_sub_deck.CardsList = self.CardsList[0:sub_deck_size]
            temp_sub_deck.add_card(epidemic_card)
            temp_sub_deck.shuffle()
            #temp_sub_deck.printCards()
            temp_deck.combine(temp_sub_deck)
            del(self.CardsList[0:sub_deck_size])

        #for remaining sub_deck
        epidemic_card = Card("Player",888,888)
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
    def __init__(self, name, location = 2):
        self.name = name
        self.hand = Deck()
        self.location = location

    def print_hand(self):
        print(f"Player : {self.name} \n")
        self.hand.printCards()

    def find_city_card(self, city_number_check):
        for temp_card_2 in self.hand.CardsList:
            if temp_card_2.city_number == city_number_check: return temp_card_2
        else: return

    def move(self, city_number):
        global game_map
        if city_number in game_map.cities[self.location].connected_to_city:
            self.location = city_number

    def direct_flight(self, city_number):
        temp_card_3 = self.find_city_card(city_number)
        if temp_card_3 is not None:
            self.location = temp_card_3.city_number
            self.hand.CardsList.remove(temp_card_3)
        else:
            print("Do not have player card for selected city")

    def charter_flight(self, city_number):
        temp_card_3 = self.find_city_card(self.location)
        if temp_card_3 is not None:
            self.location = city_number
            self.hand.CardsList.remove(temp_card_3)
        else:
            print("Cannot use charter flight because you currently do not have player card for current city")

    def shuttle(self, city_number):
        global game_map
        if game_map.cities[self.location].has_research_station and game_map.cities[city_number].has_research_station:
            self.location = city_number

    def treat_virus (self, virus):
        global game_map
        global virus_cured_state
        if virus_cured_state[virus]:
            game_map.cities[self.location].virus_cubes[virus] = 0
        elif game_map.cities[self.location].virus_cubes[virus] > 0:
            game_map.cities[self.location].virus_cubes[virus] = game_map.cities[self.location].virus_cubes[virus] - 1
        else:
                #do nothing

    def build_research_station(self):
        global game_map
        temp_card_3 = self.find_city_card(self.location)
        if temp_card_3 is not None:
            self.location = game_map.cities[self.location].has_research_station
            self.hand.CardsList.remove(temp_card_3)
        else:
            print("Cannot build research station because you currently do not have player card for current city")


class City:
    def __init__(self, city_number, name):
        self.city_number = city_number
        self.name = name
        self.hand = []
        self.virus_cubes = [0,0,0,0]
        self.connected_to_city = [999,999,999,999,999,999]
        self.has_research_station = False

    def infect(self, virus, outbreak_city_list = []):
        if self.virus_cubes[virus] < 3:
            self.virus_cubes[virus] = self.virus_cubes[virus] + 1
        else:
            outbreak_city_list = outbreak_city_list.append(self.city_number)
            self.outbreak(virus, outbreak_city_list)

    def epidemic_infect(self, virus, outbreak_city_list = []):
        if self.virus_cubes[virus] == 0:
            self.virus_cubes[virus] = 3
        else:
            outbreak_city_list = outbreak_city_list.append(self.city_number)
            self.outbreak(virus, outbreak_city_list)


    def outbreak(self, virus,outbreak_city_list ):
        global num_outbreaks, game_end, game_map
        num_outbreaks = num_outbreaks + 1
        if num_outbreaks > outbreak_limit:
            game_end = True
            print("Game over, too many outbreaks")
        else:
            for index in self.connected_to_city:
                temp_city = self.connected_to_city[index]
                if temp_city != 999:
                    if temp_city not in outbreak_city_list:
                        game_map.cities[temp_city].infect(virus, outbreak_city_list)

    def print(self):
        print(f" City name is {self.name} and city number is {self.city_number}" )
        print(f" Virus cubes are {self.virus_cubes[0]} ; {self.virus_cubes[1]} ; {self.virus_cubes[2]} ; {self.virus_cubes[3]}")

class GameMap:
    def __init__(self, path):
        self.path = path
        self.cities = []

    def populate(self):
        a = pd.read_excel(self.path, sheet_name="Map")
        for i in range(48):
            temp_city_num = a['City number'].loc[i]
            temp_city_name = a['Name'].loc[i]
            temp_city = City(temp_city_num,temp_city_name)
            if i == 2: temp_city.has_research_station = 1
            self.cities.append(temp_city)

            for j in range(6):
                if not(pd.isna(a['Connection ' + str(j+1)][i])):
                    self.cities[i].connected_to_city[j] = a['Connection ' + str(j+1)][i];
                    #print(f" mapping {a['Connection ' + str(j+1)][i]}")
                else: self.cities[i].connected_to_city[j] = 999

    def print_board(self):
        num_city = len(self.cities)
        for i in range(num_city):
            print(f"Entry {self.cities[i].name}  {self.cities[i].city_number}  {self.cities[i].connected_to_city[0]}")

#######################################################
#######################################################

def implement(player, player_action, player_action_city, virus = 0):
    if player_action == "Move":
        player.move(player_action_city)
    elif player_action == "Direct flight":
        player.direct_flight(player_action_city)
    elif player_action == "Chartered flight":
        player.charter_flight(player_action_city)
    elif player_action == "Build research station":
        player.build_research_station(player_action_city)
    elif player_action == "Treat":
        player.treat_virus(virus)
    elif player_action == "Shuttle":
        player.shuttle(player_action_city)
    elif player_action == "":

    else:
        #do nothing'


### setup game:

num_outbreaks = 0
infection_level = 2
game_end = False
outbreak_limit = 7
virus_cured_state = [False, False, False,False]

# create cities
file = "Map.xlsx"
game_map = GameMap(file)
game_map.populate()
#board.print_board()

# enter players
players_input = "David Charne" #input("Please enter two to four player names separated by space ")
player_names = str.split(players_input, " ")
num_players = len(player_names)
if num_players < 2 or num_players > 4:
    print( "incorrect number of players entered")
players = []

for i in range(num_players):
    temp_player = Player(player_names[i])
    players.append(temp_player)

# create player deck
num_epidemic_cards = 4 # input("Please enter number of epidemic cards, must be between 4 and 6 ")
playerDeck = PlayerDeck()
playerDeck.create_deck()
playerDeck.shuffle()
playerDeck.starting_deal(players)
playerDeck.add_epidemic_cards(int(num_epidemic_cards))
#for player in players:
#    player.print_hand()

# create infection deck
infectDeck = InfectionDeck()
infectDeck.setup()
infectDeck.shuffle()

# starting infections
##infect 3 cities with 3
for i in range(3):
    temp_card = infectDeck.draw_card()
    for j in range(3):
        game_map.cities[temp_card.city_number].infect(temp_card.virus_number)
##infect 3 cities with 2
for i in range(3):
    temp_card = infectDeck.draw_card()
    for j in range(2):
        game_map.cities[temp_card.city_number].infect(temp_card.virus_number)
##infect 3 cities with 1
for i in range(3):
    temp_card = infectDeck.draw_card()
    game_map.cities[temp_card.city_number].infect(temp_card.virus_number)

for card in infectDeck.DiscardDeck.CardsList:
   game_map.cities[card.city_number].print()

### game play
#player p
p = 0

while not game_end:
    #   player actions
    for i in range(4):
        player_action = input(" Please input your action and the related city or virus")
       # player_action_temp = str.split(players_input, " ")
        #player_action_city = input(" Please input related city")
        implement(players[p], player_action[0], player_action[1] )

    #   draw and resolve player cards
    for i in range(2):
        card = playerDeck.draw_card()
        if not card.is_epidemic():
            players[p].hand.add_card(card)
        else:
            # epidemic cards
            temp_card = infectDeck.draw_bottom_card()
            game_map.cities[temp_card.city_number].epidermic_infect()
            infectDeck.intensify()

    #   draw infection cards
    for i in range(infection_level):
        temp_card = infectDeck.draw_card()
        game_map.cities[temp_card.city_number].infect(temp_card.virus_number)
    #move to next player
    if p < num_players -1:
        p = p + 1
    else:
        p =0






