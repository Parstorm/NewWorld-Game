# Sælgepriser for hvert ressource
RESOURCE_PRICES = {
    "Guld": 50,
    "Træ": 10,
    "Kul": 15,
    "Korn": 5,
    "Husdyr": 20,
    "Sten": 5
}


class Economy:
    def __init__(self):
        self.treasury = 500  #start penge


    def calculate_tick_income(self, player_provinces):
        #Beregner hvor mange penge spilleren tjener på et tick
        #baseret på ressourcerne i de provinser, de ejer (defineret i et andet modul).
        total_income = 0

        for province in player_provinces:
            # Hent prisen for provinsens ressource (hvis den findes)
            price = RESOURCE_PRICES.get(province.resource, 0)
            total_income += price

        return total_income

    def process_turn(self, player_provinces):
        # Trækker eller lægger til treasury og returnerer det tjente beløb.
        income = self.calculate_tick_income(player_provinces)
        self.treasury += income
        return income
