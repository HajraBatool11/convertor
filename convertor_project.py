# import tkinter as tk
# import gui

import requests

def menue():
    while True:
        print("\nMain Converter Menu")
        print("a: Temperature Converter")
        print("b: Weight Converter")
        print("c: Length Converter")
        print("d: Currency Converter")
        print("e: Volume Converter")
        print("f: Area Converter")
        print("g: View History")
        print("h: Exit")
        choice = input("Select option: ")
        if choice == "a":
            Temprature.temprature_convertor()
        elif choice == "b":
            Weight.Weight_convertor()
        elif choice == "c":
            Length.length_convertor()
        elif choice == "d":
            Currency.currency_converter()
        elif choice == "e":
            Volume.volume_converter()
        elif choice == "f":
            Area.area_converter()
        elif choice == "g":
            History.show_history()
        elif choice == "h":
            break
        else:
            print("Invalid choice.")

class Temprature:
    @staticmethod
    def cal_to_far(C):
        f = C * (9/5) + 32
        History.add_to_history(f"{C} Celsius = {f} Fahrenheit")
        print("Your", C, "in Fahrenheit is : ")
        return f

    @staticmethod
    def far_to_cal(F):
        c = (F - 32) * (5/9)
        History.add_to_history(f"{F} Fahrenheit = {c} Celsius")
        print("Your", F, "in Celsius is: ")
        return c

    @staticmethod
    def far_to_kal(f):
        k = (f - 32) * 5/9 + 273.15
        History.add_to_history(f"{f} Fahrenheit = {k} Kelvin")
        print("Your", f, "in Kelvin is: ")
        return k

    @staticmethod
    def kal_to_far(k):
        f = (k - 273.15) * (9/5) + 32
        History.add_to_history(f"{k} Kelvin = {f} Fahrenheit")
        print("Your", k, "in Fahrenheit is: ")
        return f

    @staticmethod
    def cal_to_kal(c):
        k = c + 273.15
        History.add_to_history(f"{c} Celsius = {k} Kelvin")
        print("Your", c, "in Kelvin is:")
        return k

    @staticmethod
    def kal_to_cal(k):
        c = k - 273.15
        History.add_to_history(f"{k} Kelvin = {c} Celsius")
        print("Your", k, "in Celsius is:")
        return c

    @staticmethod
    def temprature_convertor():
        while True:
            print("Temperature Converter")
            print("1: Celsius to Fahrenheit")
            print("2: Fahrenheit to Celsius")
            print("3: Celsius to Kelvin")
            print("4: Kelvin to Celsius")
            print("5: Fahrenheit to Kelvin")
            print("6: Kelvin to Fahrenheit")
            print("7: Exit")

            c = int(input("Enter number you want to convert: "))
            if c == 7:
                break

            val = float(input("Enter temperature: "))

            if c == 1:
                print(Temprature.cal_to_far(val))
            elif c == 2:
                print(Temprature.far_to_cal(val))
            elif c == 3:
                print(Temprature.cal_to_kal(val))
            elif c == 4:
                print(Temprature.kal_to_cal(val))
            elif c == 5:
                print(Temprature.far_to_kal(val))
            elif c == 6:
                print(Temprature.kal_to_far(val))
            else:
                print("Invalid choice. Try again.")

class Weight:

    @staticmethod
    def kg_to_P(kg):
        p = kg * 2.20462
        History.add_to_history(f"{kg} Kilograms = {p} Pounds")
        print("Your", kg, "in Pounds is:")
        return p

    @staticmethod
    def P_to_Kg(p):
        kg = p / 2.20462
        History.add_to_history(f"{p} Pounds = {kg} Kilograms")
        print("Your", p, "in Kilograms is:")
        return kg

    @staticmethod
    def G_to_Kg(g):
        kg = g / 1000
        History.add_to_history(f"{g} Grams = {kg} Kilograms")
        print("Your", g, "in Kilogram is:")
        return kg

    @staticmethod
    def Kg_to_G(kg):
        g = kg * 1000
        History.add_to_history(f"{kg} Kilograms = {g} Grams")
        print("Your", kg, "in gram is:")
        return g

    @staticmethod
    def Ou_to_G(o):
        g = o * 28.3495
        History.add_to_history(f"{o} Ounces = {g} Grams")
        print("Your", o, "in gram is:")
        return g

    @staticmethod
    def G_to_Ou(g):
        o = g / 28.3495
        History.add_to_history(f"{g} Grams = {o} Ounces")
        print("Your", g, "in ounces is:")
        return o

    @staticmethod
    def Tn_to_Kg(t):
        kg = t * 1000
        History.add_to_history(f"{t} Tons = {kg} Kilograms")
        print("Your", t, "in Kilogram is:")
        return kg

    @staticmethod
    def Kg_to_Tn(kg):
        t = kg / 1000
        History.add_to_history(f"{kg} Kilograms = {t} Tons")
        print("Your", kg, "in Tons is:")
        return t

    @staticmethod
    def Weight_convertor():
        while True:
            print("Weight Converter")
            print("1: Kilogram to Pounds")
            print("2: Pounds to Kilogram")
            print("3: Gram to Kilogram")
            print("4: Kilogram to Gram")
            print("5: Ounces to Gram")
            print("6: Gram to Ounces")
            print("7: Tones to Kilogram")
            print("8: Kilogram to Tones")
            print("9: Exit")

            c = int(input("Enter number you want to convert: "))
            if c == 9:
                break

            val = float(input("Enter value: "))

            if c == 1:
                print(Weight.kg_to_P(val))
            elif c == 2:
                print(Weight.P_to_Kg(val))
            elif c == 3:
                print(Weight.G_to_Kg(val))
            elif c == 4:
                print(Weight.Kg_to_G(val))
            elif c == 5:
                print(Weight.Ou_to_G(val))
            elif c == 6:
                print(Weight.G_to_Ou(val))
            elif c == 7:
                print(Weight.Tn_to_Kg(val))
            elif c == 8:
                print(Weight.Kg_to_Tn(val))
            else:
                print("Invalid choice. Try again.")

class Volume:
    @staticmethod
    def liter_to_milliliter(l):
        ml = l * 1000
        History.add_to_history(f"{l} Liters = {ml} Milliliters")
        print("Your", l, "Liters in Milliliters is:")
        return ml

    @staticmethod
    def milliliter_to_liter(ml):
        l = ml / 1000
        History.add_to_history(f"{ml} Milliliters = {l} Liters")
        print("Your", ml, "Milliliters in Liters is:")
        return l

    @staticmethod
    def liter_to_gallon(l):
        gallon = l / 3.78541
        History.add_to_history(f"{l} Liters = {gallon} Gallons")
        print("Your", l, "Liters in Gallons is:")
        return gallon

    @staticmethod
    def gallon_to_liter(g):
        l = g * 3.78541
        History.add_to_history(f"{g} Gallons = {l} Liters")
        print("Your", g, "Gallons in Liters is:")
        return l

    @staticmethod
    def volume_converter():
        while True:
            print("\nVolume Converter")
            print("1: Liter to Milliliter")
            print("2: Milliliter to Liter")
            print("3: Liter to Gallon")
            print("4: Gallon to Liter")
            print("5: Exit")

            c = int(input("Enter choice: "))
            if c == 5:
                break

            val = float(input("Enter value: "))

            if c == 1:
                print(Volume.liter_to_milliliter(val))
            elif c == 2:
                print(Volume.milliliter_to_liter(val))
            elif c == 3:
                print(Volume.liter_to_gallon(val))
            elif c == 4:
                print(Volume.gallon_to_liter(val))
            else:
                print("Invalid choice. Try again.")


import requests

API_KEY = "d2de8ae7e0146a628f56e65c"
base_url = f"https://v6.exchangerate-api.com/v6/{API_KEY}"

class Currency:
    @staticmethod
    def convert_currency(amount, from_currency, to_currency):
        url = f"{base_url}/pair/{from_currency}/{to_currency}/{amount}"
        response = requests.get(url)
        data = response.json()

        # Check API result
        if data.get("result") != "success":
            print("Error:", data)
            return "Conversion failed. Please check currency codes and try again."

        # Only return the converted result
        converted_amount = data["conversion_result"]

        # ✅ Add to history (just like your length converter methods)
        History.add_to_history(f"{amount} {from_currency} = {converted_amount} {to_currency}")

        print(f"Your {amount} {from_currency} in {to_currency} is:")
        return converted_amount

    @staticmethod
    def currency_converter():
        while True:
            print("\nCurrency Converter")
            print("Type 'exit' to quit.")
            amount = input("Enter amount: ")
            if amount.lower() == 'exit':
                break
            try:
                amount = float(amount)
            except ValueError:
                print("Please enter a valid number.")
                continue

            from_currency = input("From currency code (e.g., USD): ").upper()
            to_currency = input("To currency code (e.g., EUR): ").upper()
            Currency.convert_currency(amount, from_currency, to_currency)



class Length:
    @staticmethod
    def meter_to_kilometer(m):
        km = m / 1000
        History.add_to_history(f"{m} Meters = {km} Kilometers")
        print("Your", m, "in Kilometers is:")
        return km

    @staticmethod
    def kilometer_to_meter(km):
        m = km * 1000
        History.add_to_history(f"{km} Kilometers = {m} Meters")
        print("Your", km, "in Meters is:")
        return m

    @staticmethod
    def centimeter_to_meter(cm):
        m = cm / 100
        History.add_to_history(f"{cm} Centimeters = {m} Meters")
        print("Your", cm, "in Meters is:")
        return m

    @staticmethod
    def meter_to_centimeter(m):
        cm = m * 100
        History.add_to_history(f"{m} Meters = {cm} Centimeters")
        print("Your", m, "in Centimeters is:")
        return cm

    @staticmethod
    def inch_to_centimeter(inch):
        cm = inch * 2.54
        History.add_to_history(f"{inch} Inches = {cm} Centimeters")
        print("Your", inch, "in Centimeters is:")
        return cm

    @staticmethod
    def centimeter_to_inch(cm):
        inch = cm / 2.54
        History.add_to_history(f"{cm} Centimeters = {inch} Inches")
        print("Your", cm, "in Inches is:")
        return inch

    @staticmethod
    def foot_to_meter(ft):
        m = ft * 0.3048
        History.add_to_history(f"{ft} Feet = {m} Meters")
        print("Your", ft, "in Meters is:")
        return m

    @staticmethod
    def meter_to_foot(m):
        ft = m / 0.3048
        History.add_to_history(f"{m} Meters = {ft} Feet")
        print("Your", m, "in Feet is:")
        return ft

    @staticmethod
    def length_convertor():
        while True:
            print("\nLength Converter")
            print("1: Meter to Kilometer")
            print("2: Kilometer to Meter")
            print("3: Centimeter to Meter")
            print("4: Meter to Centimeter")
            print("5: Inch to Centimeter")
            print("6: Centimeter to Inch")
            print("7: Foot to Meter")
            print("8: Meter to Foot")
            print("9: Exit")

            c = int(input("Enter number you want to convert: "))
            if c == 9:
                break

            val = float(input("Enter value: "))

            if c == 1:
                print(Length.meter_to_kilometer(val))
            elif c == 2:
                print(Length.kilometer_to_meter(val))
            elif c == 3:
                print(Length.centimeter_to_meter(val))
            elif c == 4:
                print(Length.meter_to_centimeter(val))
            elif c == 5:
                print(Length.inch_to_centimeter(val))
            elif c == 6:
                print(Length.centimeter_to_inch(val))
            elif c == 7:
                print(Length.foot_to_meter(val))
            elif c == 8:
                print(Length.meter_to_foot(val))
            else:
                print("Invalid choice. Try again.")
class Area:
    @staticmethod
    def square_meter_to_square_kilometer(sqm):
        sqkm = sqm / 1_000_000
        History.add_to_history(f"{sqm} Square Meters = {sqkm} Square Kilometers")
        print("Your", sqm, "Square Meters in Square Kilometers is:")
        return sqkm

    @staticmethod
    def square_kilometer_to_square_meter(sqkm):
        sqm = sqkm * 1_000_000
        History.add_to_history(f"{sqkm} Square Kilometers = {sqm} Square Meters")
        print("Your", sqkm, "Square Kilometers in Square Meters is:")
        return sqm

    @staticmethod
    def square_meter_to_square_foot(sqm):
        sqft = sqm * 10.7639
        History.add_to_history(f"{sqm} Square Meters = {sqft} Square Feet")
        print("Your", sqm, "Square Meters in Square Feet is:")
        return sqft

    @staticmethod
    def square_foot_to_square_meter(sqft):
        sqm = sqft / 10.7639
        History.add_to_history(f"{sqft} Square Feet = {sqm} Square Meters")
        print("Your", sqft, "Square Feet in Square Meters is:")
        return sqm

    @staticmethod
    def area_converter():
        while True:
            print("\nArea Converter")
            print("1: Square Meter to Square Kilometer")
            print("2: Square Kilometer to Square Meter")
            print("3: Square Meter to Square Foot")
            print("4: Square Foot to Square Meter")
            print("5: Exit")

            c = int(input("Enter choice: "))
            if c == 5:
                break

            val = float(input("Enter value: "))

            if c == 1:
                print(Area.square_meter_to_square_kilometer(val))
            elif c == 2:
                print(Area.square_kilometer_to_square_meter(val))
            elif c == 3:
                print(Area.square_meter_to_square_foot(val))
            elif c == 4:
                print(Area.square_foot_to_square_meter(val))
            else:
                print("Invalid choice. Try again.")

class History:
    history = []

    @classmethod
    def add_to_history(cls, record):
        cls.history.append(record)
        with open("history.txt", "a") as file:
            file.write(record + "\n")

    @classmethod
    def show_history(cls):
        print("\n--- Conversion History ---")
        try:
            with open("history.txt", "r") as file:
                content = file.read()
                if content.strip() == "":
                    print("No history available.")
                else:
                    print(content)
        except FileNotFoundError:
            print("No history available.")

if __name__ == "__main__":
    menue()
