cardnumber = input("Enter a credit card number to be verified: ")
digits = [int(d) for d in cardnumber]


digits.reverse()

for i in range(1, len(digits), 2):
    doubled = digits[i] * 2
    if doubled > 9:
        doubled -= 9
    digits[i] = doubled

total = sum(digits)

if total % 10 == 0:
    print("✅ Valid credit card number!")
else:
    print("❌ Invalid credit card number.")


