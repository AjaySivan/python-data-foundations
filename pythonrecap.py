
def multiply_list(numbers):
    return sum(numbers)*2

def even_numbers():
    for i in range(1,21):
        if i % 2 == 0:
            print(i)
def large_population_countries():
    countries = {
        "India" : 400000,
        "China" : 100000,
        "America" : 500000,
    }
    for country, population in countries.items():
        if population > 100000:
            print ( country, "-", population)
print (multiply_list([3,4,5,6]))
even_numbers()
large_population_countries()