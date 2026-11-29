# Title: Rogue Dungeon Auto-Solver
# A tiny ASCII dungeon crawler that automatically navigates through procedurally generated rooms,
# fights random monsters, collects treasure, and tries to reach the exit. The AI uses simple
# heuristics to decide when to fight, flee, or move, making it entertaining to watch unfold.

import random

class Game:
    def __init__(self):
        self.player_hp = 20
        self.player_gold = 0
        self.level = 1
        self.turn = 0
        self.log = []
        
    def log_msg(self, msg):
        self.log.append(f"[T{self.turn}] {msg}")
        
    def new_room(self):
        self.turn += 1
        rand = random.random()
        
        if rand < 0.4:  # Monster room
            monster_hp = random.randint(3, 8)
            monster_dmg = random.randint(1, 3)
            monster_name = random.choice(["Goblin", "Orc", "Troll", "Dragon"])
            self.log_msg(f"Encountered {monster_name}! (HP: {monster_hp})")
            
            while monster_hp > 0 and self.player_hp > 0:
                if self.player_hp < 5 and random.random() < 0.6:
                    self.log_msg("Fleeing in terror!")
                    break
                    
                self.player_hp -= max(0, monster_dmg - random.randint(0, 2))
                monster_hp -= random.randint(1, 4)
                self.log_msg(f"  Combat: Player HP {self.player_hp}, {monster_name} HP {monster_hp}")
                
            if monster_hp <= 0:
                gold = random.randint(5, 15)
                self.player_gold += gold
                self.log_msg(f"Victory! Gained {gold} gold")
                
        elif rand < 0.75:  # Treasure room
            gold = random.randint(10, 25)
            self.player_gold += gold
            self.log_msg(f"Found treasure chest! +{gold} gold")
            
        else:  # Healing potion
            heal = random.randint(5, 10)
            self.player_hp = min(20, self.player_hp + heal)
            self.log_msg(f"Found healing potion! HP now {self.player_hp}")
            
    def run_until_end(self):
        while self.player_hp > 0 and self.turn < 20:
            self.new_room()
            
        self.log_msg("=" * 40)
        if self.player_hp <= 0:
            self.log_msg("GAME OVER - Adventurer defeated!")
        else:
            self.log_msg(f"ESCAPED! Final HP: {self.player_hp}, Gold: {self.player_gold}")
            
    def display(self):
        print("\n" + "=" * 50)
        print("⚔️  ROGUE DUNGEON AUTO-SOLVER ⚔️")
        print("=" * 50)
        for msg in self.log[-25:]:
            print(msg)
        print("=" * 50)

game = Game()
game.run_until_end()
game.display()
