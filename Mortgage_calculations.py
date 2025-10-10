"""
FINE_3300 – Assignment 1
Kael Dimitrov
Question 1 – Mortgage Payments

What this program is doing:
Calculates Canadian fixed-rate mortgage payments for these schedules:
Monthly, Semi-monthly, Bi-weekly, Weekly, Rapid Bi-weekly, and Rapid Weekly.

Uses semi-annual compounding.
Shows all payment amounts rounded to cents.

Formulas I used:
PVA(r, n) = (1 - (1 + r)^(-n)) / r

Payment = Principal / PVA(r, n)

r = (1 + j/2)^(2/m) - 1
"""

# Making the MortgagePayment class that handles all the calculations
class MortgagePayment:

    # Sets up the interest rate and amortization period when the class starts
    def __init__(self, quoted_rate_percent, amortization_years):
        self.__annual_rate = quoted_rate_percent / 100.0 
        self.__amort_years = int(amortization_years)

    # Finds the Present Value of an Annuity (PVA)
    # This helps figure out how much a series of equal payments is worth
    def __pva(self, r, n):
        return n if r == 0 else (1 - (1 + r) ** (-n)) / r

    # Calculates a single payment based on how often you pay (monthly, weekly, etc.)
    # Converts the semi-annual rate to the rate per payment and uses the annuity formula
    def __pmt(self, principal, payments_per_year):
        m = float(payments_per_year)
        r = (1 + self.__annual_rate / 2) ** (2 / m) - 1 
        n = self.__amort_years * int(m)
        return principal / self.__pva(r, n)

    # Uses __pmt to get all payment types and returns them together
    def payments(self, principal):
        monthly = self.__pmt(principal, 12)
        semi_monthly = self.__pmt(principal, 24)
        bi_weekly = self.__pmt(principal, 26)
        weekly = self.__pmt(principal, 52)

        # Rapid payments are just smaller payments done more often.
        return {
            "Monthly": round(monthly, 2),
            "Semi-monthly": round(semi_monthly, 2),
            "Bi-weekly": round(bi_weekly, 2),
            "Weekly": round(weekly, 2),
            "Rapid Bi-weekly": round(monthly / 2, 2),
            "Rapid Weekly": round(monthly / 4, 2),
        }


# Runs the program (only happens when this file is run directly)
# Asks for user input and prints all the payment results
if __name__ == "__main__":
    principal = float(input("Enter Mortgage Amount: "))
    rate = float(input("Enter the quoted Annual Interest Rate: "))
    years = int(input("Enter the Amortization period in years: "))
    
    mp = MortgagePayment(rate, years)
    
    print("\nMortgage Payments:")
    for freq, amount in mp.payments(principal).items():
        print(f"{freq} Payment: ${amount:,.2f}")
        
