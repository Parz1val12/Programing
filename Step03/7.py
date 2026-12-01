SECRET = "python"

guess = input("Guess he word: ")

if guess.lower() == SECRET.lower():
    print("CORRECT")

else:
    print("INCORRECT")