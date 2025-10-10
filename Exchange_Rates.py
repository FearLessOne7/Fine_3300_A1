"""
FINE_3300 – Assignment 1
Kael Dimitrov
Question 2 – Exchange Rates

This program reads exchange rate data from the BankOfCanadaExchangeRates.csv file.
It finds the most recent USD/CAD rate from the last line in the file
and converts entered amounts between USD and CAD.
Only the USD/CAD is required for this assignment.
The final converted value is rounded to cents.
"""

class ExchangeRates:
    
    # Initializes the class and retrieves the latest USD/CAD rate from the file.
    def __init__(self):
        self.__file_path = '/Users/kaeldimitrov/Documents/Fine_3300_A1/BankOfCanadaExchangeRates.csv'
        self.__usd_cad_rate = self.__read_file()

    # Reads the CSV file, finds the USD/CAD column, and extracts the latest value.
    def __read_file(self):
        fstream = open(self.__file_path, "r")
        lines = fstream.readlines()
        fstream.close()

        header = lines[0].strip().split(',')
        last_line = lines[-1].strip().split(',')

        usd_cad_index = header.index('USD/CAD')
        usd_cad_rate = float(last_line[usd_cad_index])

        return usd_cad_rate

    # Converts an entered amount between USD and CAD.
    # It multiplies or divides depending on which direction the user selects.
    def convert(self, amount, from_currency, to_currency):
        if from_currency.upper() == 'USD' and to_currency.upper() == 'CAD':
            return amount * self.__usd_cad_rate
        elif from_currency.upper() == 'CAD' and to_currency.upper() == 'USD':
            return amount / self.__usd_cad_rate
        else:
            print("Only USD and CAD conversions are supported.")
            return None


# Runs the conversion when executed directly.
# asks for user input, performs the conversion, and prints the result.
if __name__ == "__main__":
    ex = ExchangeRates()
    print(f"\nLatest USD/CAD exchange rate: {ex._ExchangeRates__usd_cad_rate:.4f}")

amount = float(input("Enter the amount you want to convert: "))
from_currency = input("Convert from (USD or CAD): ").strip()
to_currency = input("Convert to (USD or CAD): ").strip()

converted_amount = ex.convert(amount, from_currency, to_currency)

if converted_amount is not None:
    print("\n" + "-" * 30)
    print(f"\nExchange Rate (USD/CAD): {ex._ExchangeRates__usd_cad_rate:.4f}")
    print(f"\n{amount:,.2f} {from_currency.upper()} = {converted_amount:,.2f} {to_currency.upper()}")
    print("\n" + "-" * 30)

