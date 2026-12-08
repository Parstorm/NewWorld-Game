# Importerer basisbefolkningen
from ProvincesCode import BASE_POPULATION

# Sælgepriser for hvert ressource
RESOURCE_PRICES = {
    "Gold": 50,
    "Timber": 10,
    "Coal": 15,
    "Grain": 5,
    "Livestock": 20
}


class Economy:
    def __init__(self):
        self.treasury = 500  # start penge

    def calculate_income(self, player_provinces):
        if not player_provinces:
            return 0

        # Tæl hvor mange provinser spilleren har af hver ressource
        resource_counts = {}
        for province in player_provinces:
            res = province.resource
            resource_counts[res] = resource_counts.get(res, 0) + 1

        total_income = 0

        # Basisindtægt fra ressourcer med gradvis mætning efter 3 provinser af samme type
        for province in player_provinces:
            res = province.resource
            base_price = RESOURCE_PRICES.get(res, 0)
            count = resource_counts[res]

            if count <= 3:
                adjusted_price = base_price
            else:
                excess = count - 3
                multiplier = 0.7 ** excess
                adjusted_price = base_price * multiplier

            total_income += adjusted_price

        # Beskatning af befolkning
        total_population = sum(province.population for province in player_provinces)
        population_tax = total_population // 500
        total_income += population_tax

        # Gradvis påvirkning ud fra total befolkning vs. standard (1000 pr. provins)
        expected_population = len(player_provinces) * BASE_POPULATION
        if expected_population > 0:
            ratio = total_population / expected_population

            # Blødt kurveforløb: under 1.0 svækker indkomsten, over 1.0 styrker den
            # Begrænset mellem 0.5x (50%) og 1.5x (150%), så det forbliver balanceret
            population_multiplier = (ratio ** 0.5)
            population_multiplier = max(0.5, min(1.5, population_multiplier))

            total_income *= population_multiplier

        return int(total_income)

    def process_tick(self, player_provinces):
        income = self.calculate_income(player_provinces)
        self.treasury += income
        return income

    # Ny metode til at betale for kolonisering
    def spend(self, amount):
        if self.treasury >= amount:
            self.treasury -= amount
            return True  # Betaling gennemført
        return False  # Ikke nok penge