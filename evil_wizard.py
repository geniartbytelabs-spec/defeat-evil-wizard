import random

# The Character class is the parent class for all characters in the game.
# It stores shared attributes and methods such as name, health, attack, and healing.
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.shielded = False
        self.evading = False


    # This method attacks another character.
    # Damage is randomized to make the battle more dynamic.
    def attack(self, opponent):
            damage = random.randint(self.attack_power - 5, self.attack_power + 5)
            
            if damage < 0:
                 damage = 0
                 
                 opponent.health -= damage
                 print(f"{self.name} attacks {opponent.name} for {damage} damage!")
                 
                 if opponent.health <= 0:
                      opponent.health = 0
                      print(f"{opponent.name} has been defeated!")    

    # This method heals the character.
    # Health cannot go above max_health.
    def heal(self):
        heal_amount = 20
        self.health += heal_amount

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} heals for {heal_amount}. Current health: {self.health}/{self.max_health}")                  


    # This method displays the character's current stats.
    def display_stats(self):
        print(f"{self.name}'s Stats")
        print(f"Health: {self.health}/{self.max_health}")
        print(f"Attack Power: {self.attack_power}")


# Warrior is a strong character with high health and solid attack power.
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    # Warrior has two special abilities:
    # Power Strike deals extra damage.
    # Battle Cry increases attack power.
    def special_ability(self, opponent):
        print("Choose Warrior ability:")
        print("1. Power Strike")
        print("2. Battle Cry")

        choice = input("Enter ability choice: ")

        if choice == "1":
            damage = self.attack_power + 15
            opponent.health -= damage
            print(f"{self.name} uses Power Strike for {damage} damage!")
        elif choice == "2":
            self.attack_power += 5
            print(f"{self.name} uses Battle Cry! Attack power increased to {self.attack_power}.")
        else:
            print("Invalid ability choice.")

# Mage has lower health but stronger attack power.
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    # Mage has two special abilities:
    # Fireball deals heavy damage.
    # Arcane Heal restores extra health.
    def special_ability(self, opponent):
        print("Choose Mage ability:")
        print("1. Fireball")
        print("2. Arcane Heal")

        choice = input("Enter ability choice: ")

        if choice == "1":
            damage = self.attack_power + 20
            opponent.health -= damage
            print(f"{self.name} casts Fireball for {damage} damage!")
        elif choice == "2":
            heal_amount = 30
            self.health += heal_amount

            if self.health > self.max_health:
                self.health = self.max_health

            print(f"{self.name} uses Arcane Heal. Current health: {self.health}/{self.max_health}")
        else:
            print("Invalid ability choice.")

            
# Archer is a fast character with special abilities for double attack and evasion.
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)

    # Archer has two special abilities:
    # Quick Shot attacks twice.
    # Evade avoids the next wizard attack.
    def special_ability(self, opponent):
        print("Choose Archer ability:")
        print("1. Quick Shot")
        print("2. Evade")

        choice = input("Enter ability choice: ")

        if choice == "1":
            damage1 = random.randint(self.attack_power - 5, self.attack_power + 5)
            damage2 = random.randint(self.attack_power - 5, self.attack_power + 5)
            total_damage = damage1 + damage2

            opponent.health -= total_damage
            print(f"{self.name} uses Quick Shot for {total_damage} total damage!")

        elif choice == "2":
            self.evading = True
            print(f"{self.name} prepares to evade the next attack!")

        else:
            print("Invalid ability choice.")


# Paladin is a defensive character with strong health and protection abilities.
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=22)

    # Paladin has two special abilities:
    # Holy Strike deals stronger damage.
    # Divine Shield blocks the next wizard attack.
    def special_ability(self, opponent):
        print("Choose Paladin ability:")
        print("1. Holy Strike")
        print("2. Divine Shield")

        choice = input("Enter ability choice: ")

        if choice == "1":
            damage = self.attack_power + 18
            opponent.health -= damage
            print(f"{self.name} uses Holy Strike for {damage} damage!")

        elif choice == "2":
            self.shielded = True
            print(f"{self.name} activates Divine Shield!")

        else:
            print("Invalid ability choice.")


# EvilWizard is the enemy character.
# The wizard can regenerate health and attack the player.
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    # The wizard regenerates 5 health after each player turn.
    def regenerate(self):
        if self.health > 0:
            self.health += 5

            if self.health > self.max_health:
                self.health = self.max_health

            print(f"{self.name} regenerates 5 health! Current health: {self.health}/{self.max_health}")
    
    # The wizard's attack checks if the player is evading or shielded.
    def attack(self, opponent):
        if opponent.evading:
            print(f"{opponent.name} evades the attack!")
            opponent.evading = False
            return

        if opponent.shielded:
            print(f"{opponent.name}'s Divine Shield blocks the attack!")
            opponent.shielded = False
            return

        damage = random.randint(self.attack_power - 5, self.attack_power + 5)

        if damage < 0:
            damage = 0

        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")


# This function lets the player choose a character class.
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == "1":
        return Warrior(name)
    elif class_choice == "2":
        return Mage(name)
    elif class_choice == "3":
        return Archer(name)
    elif class_choice == "4":
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)            
    

# This function controls the turn-based battle.    
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:

        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == "1":
            player.attack(wizard)

        elif choice == "2":
            player.special_ability(wizard)

        elif choice == "3":
            player.heal()

        elif choice == "4":
            player.display_stats()
            wizard.display_stats()

        else:
            print("Invalid choice. Try again.")
            continue

        if wizard.health <= 0:
            print(f"\nVictory! The wizard {wizard.name} has been defeated by {player.name}!")
            break

        print("\n--- Wizard's Turn ---")
        wizard.regenerate()
        wizard.attack(player)

        if player.health <= 0:
            print(f"\nDefeat! {player.name} has been defeated by {wizard.name}.")
            break    

# This is the main function that starts the game.
def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")

    battle(player, wizard)

# This makes sure the game only starts when this file is run directly.
if __name__ == "__main__":
    main()