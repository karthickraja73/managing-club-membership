# Student Club Membership Manager
# Using Python sets

def display_menu():
    print("\n=== Club Membership Manager ===")
    print("1. Show all members")
    print("2. Show common members")
    print("3. Show unique members")
    print("4. Add a member")
    print("5. Remove a member")
    print("6. Exit")

# Initial club members
science_club = {"karthic", "mukilan", "jana", "raja"}
art_club = {"kathir", "mukilan", "karthick", "jp"}

while True:
    display_menu()
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        all_members = science_club | art_club
        print("All members:", all_members)

    elif choice == "2":
        common_members = science_club & art_club
        print("Members in both clubs:", common_members)

    elif choice == "3":
        unique_science = science_club - art_club
        unique_art = art_club - science_club
        print("Only Science Club:", unique_science)
        print("Only Art Club:", unique_art)

    elif choice == "4":
        club = input("Add to which club? (science/art): ").lower()
        name = input("Enter member name: ").title()
        if club == "science":
            science_club.add(name)
            print(f"{name} added to Science Club.")
        elif club == "art":
            art_club.add(name)
            print(f"{name} added to Art Club.")
        else:
            print("Invalid club name.")

    elif choice == "5":
        club = input("Remove from which club? (science/art): ").lower()
        name = input("Enter member name: ").title()
        if club == "science":
            science_club.discard(name)  # discard avoids error if not present
            print(f"{name} removed from Science Club (if existed).")
        elif club == "art":
            art_club.discard(name)
            print(f"{name} removed from Art Club (if existed).")
        else:
            print("Invalid club name.")

    elif choice == "6":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number 1-6.")