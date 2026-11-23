import random

# Konstant for standard befolkningstal
BASE_POPULATION = 1000

class Province():
    def __init__(self, name):
        self.name = name
        self.resource = self.random_resource_generator()
        self.population = BASE_POPULATION


    def random_resource_generator(self):
        resource_list = ["Guld", "Træ", "Kul", "Korn", "Husdyr", "Sten"]
        return random.choice(resource_list)

# Opret tom liste og tilføj alle provinserne
provinces_list = []

provinces_list.append(Province("Alaska"))
provinces_list.append(Province("North Yukon"))
provinces_list.append(Province("South Yukon"))
provinces_list.append(Province("Inuit"))
provinces_list.append(Province("Manitoba"))
provinces_list.append(Province("British Colombia"))
provinces_list.append(Province("Cascadian Range"))
provinces_list.append(Province("Alberta"))
provinces_list.append(Province("Ontario North"))
provinces_list.append(Province("Ontario South"))
provinces_list.append(Province("Quebec"))
provinces_list.append(Province("Toronto"))
provinces_list.append(Province("Labrador"))
provinces_list.append(Province("New Brunswick"))
provinces_list.append(Province("Ohio"))
provinces_list.append(Province("New York"))
provinces_list.append(Province("Virginia"))
provinces_list.append(Province("Appalachian Range"))
provinces_list.append(Province("Florida"))
provinces_list.append(Province("North Mississippi"))
provinces_list.append(Province("Texas"))
provinces_list.append(Province("Montana"))
provinces_list.append(Province("Nevada"))
provinces_list.append(Province("California"))
provinces_list.append(Province("Baja California"))
provinces_list.append(Province("North Mexico"))
provinces_list.append(Province("South Mexico"))
provinces_list.append(Province("Yucatan"))
provinces_list.append(Province("Panama"))
provinces_list.append(Province("Peru"))
provinces_list.append(Province("Amazonas"))
provinces_list.append(Province("Maracaibo"))
provinces_list.append(Province("Guyana"))
provinces_list.append(Province("Belem"))
provinces_list.append(Province("Planalto Central"))
provinces_list.append(Province("Brasilia"))
provinces_list.append(Province("Salvador"))
provinces_list.append(Province("Rio De Janeiro"))
provinces_list.append(Province("Rio Grande Do Sul"))
provinces_list.append(Province("Rio De La Plata"))
provinces_list.append(Province("Chile"))
provinces_list.append(Province("Patagonia"))

# Gå igennem listen og print resultatet (bare så jeg kan tjekke at alt er rigtig den kan slettes senere)
for prov in provinces_list:
    print(f"Provins: {prov.name} | Ressource: {prov.resource} | Befolkning: {prov.population}")