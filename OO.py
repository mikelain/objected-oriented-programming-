class student:
    def __init__(self, name, department, level, age, school):
        self.name = name
        self. department = department
        self.level = level
        self. age = age
        self.school = school

# The __init__() method is called automatically every time the class is being used to create a new object.


student2 = student('Name: Jame Smith', 'Department: Economics Department',
                   'Level: 300 Level',  'Age: 25', 'School: Ekiti State University.')

student3 = student('Name: Jordan Mark', 'Department: Economics Department',
                   'Level: 300 Level',  'Age: 23', 'School: Ekiti State University.')

student4 = student('Name: Adeyemi Juliet', 'Department: Economics Department',
                   'Level: 300 Level',  'Age: 23', 'School: Ekiti State University.')


print(student2.name)
print(student2.department)
print(student2.level)
print(student2.age)
print(student2.school)

print(student3.name)
print(student3.department)
print(student3.level)
print(student3.age)
print(student3.school)

print(student4.name)
print(student4.department)
print(student4.level)
print(student4.age)
print(student4.school)


class car:
    def __init__(self, brand, model, year):
        pass
        self. brand = brand
        self. model = model
        self. year = year


car1 = car('Car Brand: Toyota', 'Car Model: Camry', 'year: 2020.')
car2 = car('Car Brand: Tesla', 'Car Model: Cybertruck S', 'year: 2024.')
print(car1.brand)
print(car1.model)
print(car1.year)

print(car2.brand)
print(car2.model)
print(car2.year)


# The __str__() method controls what should be returned when the class object is represented as a string.
# If the __str__() method is not set, the string representation of the object is returned:
# The string representation of an object WITHOUT the __str__() method:

class SIMPLE_FOOD:
    def __init__(self, Breakfast, Lunch, Dinner, price):
        self.Breakfast = Breakfast
        self.Lunch = Lunch
        self.Dinner = Dinner
        self.price = price

        def _str_(self):
            return f'{self.Breakfast}({self.Lunch}{self.Dinner}{self.price})'


Good_Food = SIMPLE_FOOD('Breakfast: Bread with eggs and Tea', 'Lunch: Somkey Jollof Rice and Turkey with Salad',
                        'Dinner: porridge-yam (Asaro) with chilled soft drink', 'price: #9,500')

print('SIMPLE_FOOD:- BLACK FRIDAY... "Let us STATISFIED YOUR BELLE for the day" for small money. ')
print(Good_Food.Breakfast)
print(Good_Food.Lunch)
print(Good_Food.Dinner)
print(Good_Food.price)


class Company:
    def __init__(self, Companyname, Companymotto):
        self.Companyname = Companyname
        self.Companymotto = Companymotto


mycompany = Company('Company Name: Videl Tech Company',
                    'Company Motto: let us bring your IDEA to REALITY.')
print(mycompany.Companyname)
print(mycompany.Companymotto)


class VidelTech:
    def __init__(self, Seasonings_Greetings, Thanks, promise,):
        self.Seasonings_Greetings = Seasonings_Greetings
        self.Thanks = Thanks
        self.promise = promise

    def myfunc(self):
        print(
            f'Dear Customer, {self.Seasonings_Greetings}! From our team to yours, warm wishes for a wonderful holiday season. {self.Thanks}! {self.promise}')


message = VidelTech('Hello', 'Thank you for your loyalty',
                    'WE PROMISE TO SERVE YOU BETTER.')
message.myfunc()


class VidelTech:
    def __init__(self, Seasonings_Greetings, Thanks, Promise):
        self.Seasonings_Greetings = Seasonings_Greetings
        self.Thanks = Thanks
        self.Promise = Promise  # Added new attribute

    def myVidel(self):
        print(
            f'Dear Valued Customer, {self.Seasonings_Greetings}! '
            f'From our team to yours, warm wishes for a wonderful holiday season. '
            f'{self.Thanks}! {self.Promise}'
        )


# Create an object with the new argument
message = VidelTech('Hello', 'Thank you for your loyalty',
                    'We promise to serve you better this new season.')
message.myVidel()


class Apple_Inc:
    def __init__(self, product_name, series, device_type, year, price,):
        self.product_name = product_name
        self.series = series
        self.device_type = device_type
        self.year = year
        self.price = price


Develop = Apple_Inc('product_name: iphone 14 pro max', 'series: iphone',
                    'device_type: Smartphone', 'year: September 16, 2022', 'price: #2.5 Million')

print(Develop.product_name)
print(Develop.series)
print(Develop.device_type)
print(Develop.year)
print(Develop.price)

# Elements in set2 but not in set3 So, set4 becomes:→ {2}
set2 = {2, 3, 4}
set3 = {3, 4, 5}

set4 = set2 - set3
print(set4)

# Elements in set3 but not in set2 So, set4 becomes:→ {5}
set2 = {2, 3, 4}
set3 = {3, 4, 5}

set4 = set3 - set2
print(set4)

set2 = {2, 3, 4}
set3 = {3, 4, 5}

set4 = set3 and set2
print(set4)


class Car:
    def __init__(self, brand, year, price, currency='naira'):
        self.brand = brand
        self.year = year
        self.price = price
        self.currency = currency.lower()  # normalize input

    # <-- __str__ must be at the class level (same indent as __init__)
    def __str__(self):
        if self.currency == 'naira':
            return f'{self.year} {self.brand} - ₦{self.price:,.0f}'
        elif self.currency == 'dollar':
            return f'{self.year} {self.brand} - ${self.price:,.2f}'
        else:
            return f'{self.year} {self.brand} - {self.price}'


# These two are priced in Naira
my_car = Car("Toyota Tundra", 2024, 200 * 1_000_000, 'naira')
my_car2 = Car("Mercedes-Benz G-Class", 2020, 320 * 1_000_000, 'naira')

# This one is priced in Dollars
my_car3 = Car('The Rolls-Royce Cullinan', 2025, 450_000, 'dollar')

print(my_car)
print(my_car2)
print(my_car3)
