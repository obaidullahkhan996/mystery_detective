suspects = ["Alex", "Sara", "John"]

available_clues = [
    "The security camera was disabled at 8:55 PM.",
    "Someone with a staff key entered the diamond room.",
    "John was seen leaving the museum at 8:40 PM."
]
clues = []
while True:
    print("\n=== MYSTERY DETECTIVE ===")
    print("1. View suspects")
    print("2. Investigate")
    print("3. View collected clues")
    print("4. Accuse someone")
    print("5. Exit")

    choice = input("Choose an action: ")


    if choice == "1":
        for suspect in suspects:
            print(suspect)

    elif choice == "2":
        for i, clue in enumerate(available_clues, 1):
             print(i, clue)
        selected = int(input("Which clue do you want to collect? (1-3): "))



        clue = available_clues[selected - 1]


        if clue not in clues:
            clues.append(clue)
            print("Clue collected!")

        else:
           print("You already collected this clue!")    


    elif choice == "3":
      if not clues:
        print("You haven't collected any clues yet!")
      else:
        for clue in clues:
            print("-", clue)



    elif choice == "4":
        if len(clues) < 2:
         print("You need at least 2 clues before making an accusation!")
        else:
         accusation = input("Who stole the diamond? ").strip().title()

        if accusation not in suspects:
            print("That person is not a suspect!")

        elif accusation == "Sara":
            print("Correct! Sara stole the diamond!")
            print("Case solved! You are a brilliant detective!")
            break

        else:
            print("Wrong accusation!")
            print("The thief escaped. Case closed!")
            break       

    elif choice == "5":
          print("Thanks for playing, Detective!")
          break
    else:
       print("invalid choice. try again")

    



    