import random

class Character:
    def __init__(self, attack, defense, stamina, health):
        self.attack_stat = attack
        self.defense_stat = defense
        self.stamina = stamina
        self.health = health
        self.max_health = health
        self.max_stamina = stamina
        self.health_potions = 3
        self.stamina_potions = 2
        self.strength_potions = 1
        self.xp = 0
        self.level = 1

    def attack(self, other):
        if self.stamina < 5:
            self.rest()
            return "Not enough stamina to attack!"
        damage = max(1, self.attack_stat - other.defense_stat)
        self.stamina -= 5
        if damage > 0:
            other.health -= damage
            return f"Attacked {getattr(other, 'name', other.__class__.__name__)} for {damage} damage!"
        return "No damage dealt!"

    def heal(self, amount):
        self.health = min(self.max_health, self.health + amount)
        return f"Healed for {amount}!"

    def is_alive(self):
        return self.health > 0

    def rest(self):
        self.stamina = min(self.max_stamina, self.stamina + 10)
        return "Rested and regained stamina!"

    def potions_status(self):
        return f"Health: {self.health_potions} | Stamina: {self.stamina_potions} | Strength: {self.strength_potions}"

    def level_up(self, stat_choice=None):
        self.level += 1
        if stat_choice is None:
            print("Level Up! Choose a stat to increase: Attack (1), Defense (2), Stamina (3), Health (4)")
            stat_choice = input("Enter the number: ")

        if stat_choice == "1":
            self.attack_stat += 10
            print("Attack increased by 5!")
        elif stat_choice == "2":
            self.defense_stat += 10
            print("Defense increased by 5!")
        elif stat_choice == "3":
            self.max_stamina += 10
            self.stamina += 10
            print("Stamina increased by 10!")
        elif stat_choice == "4":
            self.max_health += 20
            self.health += 20
            print("Health increased by 20!")

    def gain_xp(self, amount):
        self.xp += amount
        print(f"Gained {amount} XP! Total XP: {self.xp}")
        while self.xp >= self.level * 100:
            self.xp -= self.level * 100
            print(f"Congratulations! You reached Level {self.level + 1}!")
            self.level_up()

class Warrior(Character):
    def __init__(self, attack, defense, stamina, health, rage):
        super().__init__(attack, defense, stamina, health)
        self.rage = rage
        self.max_rage = rage

    def show_stats(self):
        stats = {
            "Health": f"{self.health}/{self.max_health}",
            "Attack": self.attack_stat,
            "Defense": self.defense_stat,
            "Stamina": f"{self.stamina}/{self.max_stamina}",
            "Rage": f"{self.rage}/{self.max_rage}",
            "Level": self.level,
            "XP": self.xp
        }
        return "\n".join(f"{k}: {v}" for k, v in stats.items())

    def berserk(self, other):
        if self.rage >= 10:
            self.rage -= 10
            temp_attack = self.attack_stat
            self.attack_stat *= 2
            print("Attack doubled! for this turn")
            result = self.attack(other)
            self.attack_stat = temp_attack
            return "Berserk attack executed! " + result
        return "Not enough rage!"

    def rest(self):
        super().rest()
        self.rage = min(self.max_rage, self.rage + 5)
        return f"Rested and regained stamina and 5 Rage points!"

class Mage(Character):
    def __init__(self, attack, defense, stamina, health, mana):
        super().__init__(attack, defense, stamina, health)
        self.mana = mana
        self.max_mana = mana

    def show_stats(self):
        stats = {
            "Health": f"{self.health}/{self.max_health}",
            "Attack": self.attack_stat,
            "Defense": self.defense_stat,
            "Stamina": f"{self.stamina}/{self.max_stamina}",
            "Mana": f"{self.mana}/{self.max_mana}",
            "Level": self.level,
            "XP": self.xp
        }
        return "\n".join(f"{k}: {v}" for k, v in stats.items())

    def super_spell(self, other):
        if self.mana >= 10:
            self.mana -= 10
            temp_attack = self.attack_stat
            self.attack_stat += 10
            print("attack increased by 10! for this turn")
            result = self.attack(other)
            self.heal(10)
            print("Healed for 10 HP!")
            self.attack_stat = temp_attack
            return "Super spell cast! " + result
        return "Not enough mana!"

    def rest(self):
        super().rest()
        self.mana = min(self.max_mana, self.mana + 5)
        return f"Rested and regained stamina and 5 Mana points!"

class Archer(Character):
    def __init__(self, attack, defense, stamina, health, agility):
        super().__init__(attack, defense, stamina, health)
        self.agility = agility
        self.max_agility = agility

    def show_stats(self):
        stats = {
            "Health": f"{self.health}/{self.max_health}",
            "Attack": self.attack_stat,
            "Defense": self.defense_stat,
            "Stamina": f"{self.stamina}/{self.max_stamina}",
            "Agility": f"{self.agility}/{self.max_agility}",
            "Level": self.level,
            "XP": self.xp
        }
        return "\n".join(f"{atribute}: {thing}" for atribute, thing in stats.items())

    def quick_shot(self, other):
        if self.agility >= 10:
            self.agility -= 10
            temp_attack = self.attack_stat
            self.attack_stat += 7
            print("attack increased by 7! for this turn")
            result = self.attack(other)
            self.defense_stat += 3
            print("Defense increased by 3 for next turn!")
            self.attack_stat = temp_attack
            return "Quick shot fired! " + result
        return "Not enough agility!"

    def rest(self):
        super().rest()
        self.agility = min(self.max_agility, self.agility + 5)
        return f"Rested and regained stamina and 5 Agility points!"

ENEMIES = {
    "Goblin":   {"health": 60, "attack": 10, "defense": 6, "stamina": 12, "xp": 20},
    "Troll":    {"health": 180,"attack": 18, "defense": 12,"stamina": 8, "xp": 50},
    "Skeleton": {"health": 70, "attack": 8, "defense": 5, "stamina": 10,"xp": 15},
    "Zombie":   {"health": 140,"attack": 12,"defense": 16,"stamina": 12,"xp": 30},
    "Dragon":   {"health": 350,"attack": 40,"defense": 25,"stamina": 30,"xp": 200},
}

class Enemy(Character):
    def __init__(self, name, stats):
        super().__init__(stats["attack"], stats["defense"], stats["stamina"], stats["health"])
        self.name = name
        self.xp = stats["xp"]

    def show_stats(self):
        stats = {
            "Health": f"{self.health}/{self.max_health}",
            "Attack": self.attack_stat,
            "Defense": self.defense_stat,
            "Stamina": f"{self.stamina}/{self.max_stamina}",
            "XP": self.xp
        }
        return "\n".join(f"{k}: {v}" for k, v in stats.items())

def select_character(choice):
    choice = choice.lower()
    if choice == "warrior":
        return Warrior(25,5,25,120,15)
    elif choice == "mage":
        return Mage(10,20,20,80,15)
    elif choice == "archer":
        return Archer(15,10,30,100,15)
    else:
        print("Invalid choice, defaulting to Warrior.")
        return Warrior(25,5,25,120,15)

def spawn_enemy(wave, index):
    if wave < 3:
        normal_enemies = {k:v for k,v in ENEMIES.items() if k!="Dragon"}
        name, stats = random.choice(list(normal_enemies.items()))
        stats = stats.copy()
        stats["health"] += wave*20 + index*10
        stats["attack"] += wave*3
        stats["defense"] += wave*2
    else:
        name, stats = "Dragon", ENEMIES["Dragon"].copy()
    enemy = Enemy(name, stats)
    print(f"{enemy.name} appears with {enemy.health} HP")
    return enemy

def enemy_turn(enemy, player):
    if enemy.stamina < 5:
        enemy.rest()
        print(f"{enemy.name} rests to regain stamina.")
        return
    actions = ["attack", "heal"]
    action = random.choice(actions)
    if action=="attack":
        print(f"{enemy.name} attacks!")
        print(enemy.attack(player))
    elif action=="heal":
        amount = random.randint(5,15)
        print(f"{enemy.name} heals for {amount} HP!")
        enemy.heal(amount)

def reward_player(player):
    reward = random.choice(["health_potion","stamina_potion","strength_potion"])
    if reward=="health_potion":
        player.health_potions += 1
        print("You found a Health Potion!")
    elif reward=="stamina_potion":
        player.stamina_potions += 1
        print("You found a Stamina Potion!")
    else:
        player.strength_potions += 1
        print("You found a Strength Potion!")

def show_panel(player, enemy):
    print("="*40)
    print("PLAYER STATUS")
    print(player.show_stats())
    print("-"*40)
    print("ENEMY STATUS")
    print(enemy.show_stats())
    print("="*40)

def main():
    print("information about game and controls...")
    print("attack costs 5 stamina, rest regains 10 stamina")
    print("Every character has a special move:")
    print("warrior uses rage for berserk, mage uses mana for super spell, archer uses agility for quick shot")
    print("special moves have different effects")
    print("Rage doubles attack for one turn")
    print("Super spell increases attack by 10 for one turn and heals for 10")
    print("Quick shot increases attack by 7 for one turn and defense by 3")
    print("each special move costs 10 points of their resource")
    print("each character regains 5 points of their resource when resting")
    print("defeating enemies gives xp, leveling up increases stats")
    print("you can use potions to heal or boost stats")
    print("defeat all enemies to win the game")
    print("Good luck!")
    input("Welcome to Cookie's Adventure RPG! Press Enter to start...")
    choice = input("Choose your character (Warrior, Mage, Archer): ")
    player = select_character(choice)
    print(f"Your character is {choice.capitalize()}!\n{player.show_stats()}\n")
    total_waves = 3
    for wave in range(total_waves):
        for enemy_index in range(3):
            enemy = spawn_enemy(wave, enemy_index)
            turn = 1
            while enemy.is_alive() and player.is_alive():
                show_panel(player, enemy)
                action = input("Choose action (1)Attack (2)Potion (3)Rest (4)Special (5)Enemy-info (6)Quit: ")
                if action=="1":
                    print(player.attack(enemy))
                elif action=="2":
                    print("Potions:", player.potions_status())
                    potion_choice = input("(1)Health (2)Stamina (3)Strength: ")
                    if potion_choice=="1" and player.health_potions>0:
                        player.heal(20)
                        player.health_potions -=1
                        print("Health increased by 20.")
                    elif potion_choice=="2" and player.stamina_potions>0:
                        player.stamina=min(player.max_stamina,player.stamina+15)
                        player.stamina_potions -=1
                        print("Stamina increased by 15.")
                    elif potion_choice=="3" and player.strength_potions>0:
                        player.attack_stat +=5
                        player.strength_potions -=1
                        print("Attack increased by 5.")
                    else:
                        print("Invalid or no potions available.")
                elif action=="3":
                    print(player.rest())
                elif action=="4":
                    if isinstance(player, Warrior):
                        print(player.berserk(enemy))
                    elif isinstance(player, Mage):
                        print(player.super_spell(enemy))
                    elif isinstance(player, Archer):
                        print(player.quick_shot(enemy))
                elif action=="5":
                    print("Enemy stats:\n", enemy.show_stats())
                    continue
                elif action=="6":
                    print("Thanks for playing!")
                    return
                else:
                    print("Invalid action.")
                if not enemy.is_alive():
                    print(f"You defeated {enemy.name}!")
                    player.gain_xp(enemy.xp)
                    reward_player(player)
                    break
                if not player.is_alive():
                    print("You have been defeated!")
                    input("Press Enter to exit...")
                    return
                enemy_turn(enemy, player)
                turn += 1
    print("Congratulations! You defeated all enemies and completed the game!")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
