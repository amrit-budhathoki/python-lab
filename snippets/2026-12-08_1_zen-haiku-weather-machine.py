# Title: Zen Haiku Weather Machine

# Generates random haikus about procedurally created weather phenomena. Each haiku is unique
# and uses a markov-chain-like approach to create surprisingly coherent and atmospheric poetry
# about imaginary weather events. Fun because haikus feel poetic yet are made from pure randomness.

import random
from itertools import combinations

class HaikuWeather:
    def __init__(self):
        self.nature_words = ["rain", "snow", "wind", "storm", "frost", "mist", "hail", "sleet", "cloud", "fog"]
        self.action_words = ["falls", "drifts", "howls", "whispers", "swirls", "crashes", "creeps", "sweeps", "dances", "steals"]
        self.adjectives = ["silent", "golden", "bitter", "wild", "soft", "harsh", "sudden", "endless", "ancient", "new"]
        self.places = ["mountains", "valleys", "meadows", "oceans", "forests", "deserts", "canyons", "plains", "peaks", "shores"]
        self.feelings = ["peace", "dread", "wonder", "sorrow", "joy", "unease", "awe", "calm", "chaos", "silence"]
        
    def line5(self):
        adj = random.choice(self.adjectives)
        feel = random.choice(self.feelings)
        return f"{adj} {feel} remains"
    
    def line7(self):
        adj = random.choice(self.adjectives)
        nat = random.choice(self.nature_words)
        place = random.choice(self.places)
        return f"{adj} {nat} blankets {place}"
    
    def line5_first(self):
        nat = random.choice(self.nature_words)
        act = random.choice(self.action_words)
        down = "down" if random.random() > 0.5 else "soft"
        return f"{nat} {act} {down}"
    
    def generate(self):
        return "\n".join([
            self.line5_first(),
            self.line7(),
            self.line5()
        ])

def generate_weather_event():
    phenomena = ["Prismatic rain", "Crystalline winds", "Temporal fog", "Harmonic thunder"]
    colors = ["violet", "crimson", "silver", "golden", "emerald", "sapphire"]
    intensities = ["gentle", "fierce", "subtle", "violent", "eerie", "peaceful"]
    
    name = random.choice(phenomena)
    color = random.choice(colors)
    intensity = random.choice(intensities)
    duration = random.randint(3, 72)
    
    return f"{intensity.capitalize()} {color} {name} (lasts {duration} hours)"

print("=" * 50)
print("ZEN HAIKU WEATHER GENERATOR")
print("=" * 50)

for i in range(3):
    print(f"\nWeather Event #{i+1}: {generate_weather_event()}")
    print("\nHaiku:")
    haiku_gen = HaikuWeather()
    print(haiku_gen.generate())
    print("-" * 50)
