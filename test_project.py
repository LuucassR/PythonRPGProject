from finalProyect.project import Warrior, Mage, Archer, select_character
import random

# Character stats: attack, defense, agility, health, mana/rage/agility

def test_heal():
    c = Warrior(25,5,25,120,15)
    c.heal(10)
    assert c.health == 120
    c.health = 115
    c.heal(10)
    assert c.health == 120
    c.health = 100
    c.heal(10)
    assert c.health == 110
    c.health = 0
    c.heal(10)
    assert c.health == 10

def test_attack():
    c = Warrior(25,5,25,120,15)
    d = Mage(10,5,15,80,30)
    result = c.attack(d)
    assert d.health == 60
    result = d.attack(c)
    assert c.health == 115
    result = c.attack(d)
    assert d.health == 40
    result = d.super_spell(c)
    assert c.health == 100
    assert d.health == 50
    c.stamina = 3
    result = c.attack(d)
    assert result == "Not enough stamina to attack!"

def test_berserk():
    c = Warrior(25,5,25,120,15)
    d = Mage(10,5,15,80,30)
    result = c.berserk(d)
    assert c.rage == 5
    assert d.health == 35
    result = c.berserk(d)
    assert result == "Not enough rage!"
    c.rage = 10
    result = c.berserk(d)

def test_super_spell():
    c = Mage(10,5,15,80,30)
    d = Warrior(25,5,25,120,15)
    result = c.super_spell(d)
    assert c.mana == 20
    assert d.health == 105
    assert c.health == 80
    result = c.super_spell(d)
    assert c.mana == 10
    assert d.health == 90
    assert c.health == 80
    result = c.super_spell(d)
    assert result == "Super spell cast! Attacked Warrior for 15 damage!"
    c.mana = 10
    d.health = 5
    result = c.super_spell(d)
    assert d.health == 5
    assert d.is_alive()
    d.health = 0
    assert not d.is_alive()

def test_select_character():
    c = select_character("warrior")
    assert isinstance(c, Warrior)
    c = select_character("mage")
    assert isinstance(c, Mage)
    c = select_character("archer")
    assert isinstance(c, Archer)
    c = select_character("unknown")
    assert isinstance(c, Warrior)

def test_reward_player():
    player = Warrior(20,10,20,100,15)
    reward = random.choice(["health_potion","stamina_potion","strength_potion"])
    if reward=="health_potion":
        player.health_potions += 1
        assert player.health_potions  == 4
    elif reward=="stamina_potion":
        player.stamina_potions += 1
        assert player.stamina_potions == 3
    else:
        player.strength_potions += 1
        assert player.strength_potions == 2
