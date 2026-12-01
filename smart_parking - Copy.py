def show_slots(slots):
    print("\nParking slots:")
    for number, occupied in enumerate(slots, start=1):
        status = "Occupied" if occupied else "Available"
        print(f"Slot {number}: {status}")
    free = sum(not occupied for occupied in slots)
    print(f"\nFree slots: {free}/{len(slots)}")


def main():
    slots = [False] * 6

    while True:
        print("\n=== Smart Parking System ===")
        print("1. View slots")
        print("2. Park a vehicle")
        print("3. Remove a vehicle")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_slots(slots)
        elif choice in ("2", "3"):
            try:
                slot_number = int(input("Enter slot number (1-5): "))
                if not 1 <= slot_number <= len(slots):
                    print("Invalid slot number.")
                    continue
            except ValueError:
                print("Please enter a valid number.")
                continue

            index = slot_number - 1
            if choice == "2":
                if slots[index]:
                    print("That slot is already occupied.")
                else:
                    slots[index] = True
                    print(f"Vehicle parked in slot {slot_number}.")
            else:
                if not slots[index]:
                    print("That slot is already available.")
                else:
                    slots[index] = False
                    print(f"Vehicle removed from slot {slot_number}.")
        elif choice == "4":
            print("Exiting Smart Parking System.")
            break
        else:
            print("Invalid option. Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
