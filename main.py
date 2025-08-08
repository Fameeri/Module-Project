from classes import *


def create_character():
    print("Choose your character class:")
    print("1. Kiro (Strong melee fighter)")
    print("2. Zane (High damage spellcaster)")
    print("3. Lyna (fast ranged attacker)")  # Potential Class Add on
    print("4. Orin (Defensive healer)")  # Potential Class Add on

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == "1":
        return Kiro(name)
    elif class_choice == "2":
        return Zane(name)
    elif class_choice == "3":
        return Lyna(name)

    elif class_choice == "4":
        return Orin(name)

    else:
        print("Invalid choice. Defaulting to Kiro.")
        return Kiro(name)


def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability 1")
        print("3. Use Special Ability 2")
        print("4. Heal")
        print("5. View Stats")

        choice = input("Choose an action: ")

        if choice == "1":
            player.attack(wizard)
        elif choice == "2":
            player.special_ability_1(wizard)
        elif choice == "3":
            player.special_ability_2(wizard)

        elif choice == "4":
            player.heal()
        elif choice == "5":
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated by {player.name}!")


def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)


if __name__ == "__main__":
    main()
