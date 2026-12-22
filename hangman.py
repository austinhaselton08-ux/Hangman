import random

words = ["interfilamentary", "concordatory", "homeliness", "trochalopoda",
         "silvanus", "quadrennials", "cokelike", "scabbier",
         "schellingian", "ganancial"]

def show_word(secret, correct):
  display = ""
  for letter in secret:
    if letter in correct:
      display += letter + " "
    else:
      display += "_ "
  print(display)

def play():
  secret = random.choice(words)
  correct = []
  guessed = []
  lives = 10

  while True:
    print()
    show_word(secret, correct)
    choice = input("Choose 1 letter to guess: ").lower()

    if len(choice) != 1 or not choice.isalpha():
      print("Please choose only 1 letter.")
      continue
    if choice in guessed:
      print("You already guessed that!")
      continue

    guessed.append(choice)

    if choice in secret:
      correct.append(choice)
      print("Correct!")
    else:
      lives -= 1
      print(f"Wrong! Lives left: {lives}")
    print(f"Guessed letters: {guessed}")

    if all(letter in correct for letter in secret):
      print(f"You win! The word was {secret}.")
      break
    if lives == 0:
      print(f"You lose! The word was {secret}.")
      break

def main():
  while True:
    play()
    while True:
      again = input("Play again? (Y/N): ").upper()
      if again in ("Y", "N"):
        break
      print("Please choose Y or N!")
    if again == "N":
      print("Bye!")
      break

main()

    

    


