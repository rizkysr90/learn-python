class Calculator:
    values = []
    def __init__(self):
        self.values = []
    def sum(self):
        total = 0
        for value in self.values:
            total += value
        return total
    def subtract(self):
        total = 0 
        for value in self.values:
            total -= value
        return total
    def divide(self):
        total = 0
        for value in self.values:
            if total == 0:
                total = value
            else:
                total /= value
        return total
    def multiply(self):
        total = 0
        for value in self.values:
            if total == 0:
                total = value
            else:
                total *= value
        return total

def main():
    # Get user input
    print("Pilih kalkuklasi yang diinginkan :")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Pembagian")
    print("4. Perkalian")

    option = input("Answer : ")
    calculator = Calculator()
    isLastNumber = False
    while not isLastNumber:
        temporaryValue = input("Masukkan angka, jika tidak ketik N : ")
        if temporaryValue == "N":
            isLastNumber = True
        else:
            number = float(temporaryValue)  # Convert to number
            calculator.values.append(number)
        
    result = 0
    match option:
        case "1":
            result = calculator.sum()
        case "2":
            result = calculator.subtract()
        case "3":
            result = calculator.divide()
        case "4":
            result = calculator.multiply()

    print(f"Result value : {result}")

if __name__ == "__main__":
    main()