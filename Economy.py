# Sælgepriser for hvert ressource
RESOURCE_PRICES = {
    "Gold": 50,
    "Timber": 10,
    "Coal": 15,
    "Grain": 5,
    "Livestock": 20,
    "Stone": 5
}


class Economy:
    def __init__(self):
        self.treasury = 500  # start penge

    def calculate_income(self, player_provinces):
        total_income = 0
        for province in player_provinces:
            price = RESOURCE_PRICES.get(province.resource, 0)
            total_income += price
        return total_income

    def process_tick(self, player_provinces):
        income = self.calculate_income(player_provinces)
        self.treasury += income
        return income

    # Ny metode til at betale for kolonisering
    def spend(self, amount):
        if self.treasury >= amount:
            self.treasury -= amount
            return True  # Betaling gennemført
        return False # Ikke nok penge