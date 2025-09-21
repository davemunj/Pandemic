class Card:
    def __init__ (self, cityNumber, virusNumber):
        self.cityNumber = cityNumber
        self.virusNumber = virusNumber

    def printCard(self):
        print("Card City: Virus = " + str(self.cityNumber) + ":" + str(self.virusNumber))

class InfectionCard(Card):
    pass

class PlayerCard(Card):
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
        newList = []
    
        while a > 0:
            temp = random.randint(0,a-1)
            newList.append(self.CardsList[temp])
            
            del(self.CardsList[temp])
            a = self.get_num_cards()
        self.CardsList = newList
        return

    def shuffle_2(self, num_switches):
        import random
        tot = self.get_num_cards()
        n = 0
        while n < num_switches:
            temp1 = random.randint(0,tot - 1)
            a = self.CardsList.pop(temp1)
            temp2 = random.randint(0,tot - 2)
            b = self.CardsList.pop(temp2)
            
            self.CardsList.insert(temp2, a  )
            self.CardsList.insert(temp1, b  )
            n = n+1
   
    def printCards(self):
        a = self.get_num_cards()
        for i in range(a):
            self.CardsList[i].printCard()

        
    
class InfectionDeck(Deck):
    def __init__(self):
        super().__init__()
        self.DiscardList = Deck()
        
        
    def setup(self, n):
        i = 0
        while i < n :
            self.add_card(InfectionCard(i, 1))
            self.add_card(InfectionCard(i + n, 2))
            self.add_card(InfectionCard(i + 2*n, 3))
            self.add_card(InfectionCard(i + 3*n, 4))
            i = i + 1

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
        self.DiscardList.printCards()
        self.CardsList = self.CardsList + self.DiscardList.CardsList
        self.DiscardList.CardsList.clear()
        
    def ResilientPopulation(self,city):
        
        city_card_removed = False
        for card in self.DiscardList.CardsList:
            if card.city_number == city:
                self.DiscardList.CardsList.remove(card)
                city_card_removed = True
        if city_card_removed == False:
            print("Selected city card not in discard pile. Please choose another city card")
            return False
        return True
    
# create starting infection deck


infectDeck = InfectionDeck()
infectDeck.setup(4)
infectDeck.shuffle()

# test intensify
##infectDeck.printCards()
##print("drawn cards")
##for i in range(5):
##    infectDeck.drawCard().printCard()
##infectDeck.intensify()
##print("infection deck after intensify")
##infectDeck.printCards()


#test Resilient population
for i in range(3):
    infectDeck.drawCard().printCard()
a = infectDeck.drawCard()
print("Card to remove")
a.printCard()
print()
for i in range(3):
    infectDeck.drawCard().printCard()
print()
infectDeck.DiscardList.printCards()
print()
print(infectDeck.ResilientPopulation(12))
infectDeck.DiscardList.printCards()



#game play

#setup phase
#   select num players and choose characters
#   setup decks
#   setup board

#while loop (game not over)
#   player actions
#   draw and resolve player cards
#       epidemic cards
#   draw infection cards






