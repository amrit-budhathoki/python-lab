# Title: Dungeon Escape Auto-Runner
# A text adventure that plays itself! Watch an AI navigate a randomly generated dungeon,
# fighting monsters and collecting treasure while trying to reach the exit. Interesting because
# it combines procedural dungeon generation with autonomous decision-making and combat simulation.

import random
from collections import deque

class Dungeon:
    def __init__(self, width=10, height=10):
        self.width, self.height = width, height
        self.grid = [['.' for _ in range(width)] for _ in range(height)]
        self.player_pos = (1, 1)
        self.exit_pos = (width-2, height-2)
        self.monsters = []
        self.treasure = []
        self.generate()
    
    def generate(self):
        self.grid[self.player_pos[1]][self.player_pos[0]] = '@'
        self.grid[self.exit_pos[1]][self.exit_pos[0]] = 'E'
        
        for _ in range(random.randint(3, 6)):
            x, y = random.randint(2, self.width-3), random.randint(2, self.height-3)
            if (x, y) != self.player_pos and (x, y) != self.exit_pos:
                self.monsters.append({'pos': (x, y), 'hp': 10})
                self.grid[y][x] = 'M'
        
        for _ in range(random.randint(2, 4)):
            x, y = random.randint(2, self.width-3), random.randint(2, self.height-3)
            if (x, y) != self.player_pos and self.grid[y][x] == '.':
                self.treasure.append((x, y))
                self.grid[y][x] = '$'
    
    def display(self):
        for row in self.grid:
            print(''.join(row))
    
    def find_nearest(self, pos, targets):
        queue = deque([(pos, 0)])
        visited = {pos}
        while queue:
            (x, y), dist = queue.popleft()
            if (x, y) in targets:
                return (x, y), dist
            for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
                nx, ny = x+dx, y+dy
                if 0 <= nx < self.width and 0 <= ny < self.height and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append(((nx, ny), dist+1))
        return None, float('inf')

class AutoPlayer:
    def __init__(self, dungeon):
        self.dungeon = dungeon
        self.pos = dungeon.player_pos
        self.hp = 30
        self.gold = 0
    
    def play_turn(self):
        monsters = {m['pos'] for m in self.dungeon.monsters if m['hp'] > 0}
        treasures = set(self.dungeon.treasure)
        
        if not monsters and self.dungeon.exit_pos in self.dungeon.grid[self.dungeon.exit_pos[1]][self.dungeon.exit_pos[0]]:
            return "exit"
        
        nearest_monster, dist_m = self.dungeon.find_nearest(self.pos, monsters)
        nearest_treasure, dist_t = self.dungeon.find_nearest(self.pos, treasures)
        
        target = nearest_treasure if dist_t < dist_m and dist_t < float('inf') else nearest_monster if dist_m < float('inf') else self.dungeon.exit_pos
        
        _, _ = self.dungeon.find_nearest(self.pos, {target})
        
        for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
            nx, ny = self.pos[0]+dx, self.pos[1]+dy
            if (nx, ny) == target:
                if target in monsters:
                    for m in self.dungeon.monsters:
                        if m['pos'] == target:
                            m['hp'] -= random.randint(3, 8)
                            if m['hp'] <= 0:
                                self.dungeon.grid[m['pos'][1]][m['pos'][0]] = '.'
                                monsters.discard(target)
                            break
                elif target in treasures:
                    self.gold += random.randint(5, 15)
                    self.dungeon.treasure.remove(target)
                    self.dungeon.grid[ny][nx] = '.'
                else:
                    self.pos = (nx, ny)
                break
        
        if self.pos == self.dungeon.exit_pos:
            return "exit"
        return "continue"

dungeon = Dungeon(12, 10)
player = AutoPlayer(dungeon)

print("🎮 DUNGEON AUTO-RUNNER 🎮\n")
for turn in range(50):
    print(f"\n--- Turn {turn+1} | HP: {player.hp} | Gold: {player.gold} ---")
    dungeon.display()
    if player.play_turn() == "exit":
        print("\n✨ ESCAPED! ✨")
        break
    print(f"Player at {player.pos}")
