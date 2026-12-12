# Title: Alien Planet Name Generator

# Generates random alien planets with quirky names, atmospheres, and survival ratings.
# Fun because it creates believable sci-fi worlds with surprising combinations that feel real.

import random

def generate_planet():
    prefixes = ["Zyx", "Krell", "Vor", "Thas", "Quin", "Nox", "Vega", "Sirius"]
    suffixes = ["-7", "-Prime", "-Beta", "-Void", "-Gate", "-Drift", "-Stone"]
    atmospheres = ["nitrogen storms", "methane clouds", "sulfuric haze", "silicon dust", 
                   "neon aurora", "crystalline fog", "radioactive steam", "psychic vapor"]
    terrains = ["obsidian cliffs", "liquid mercury seas", "floating islands", "singing canyons",
                "crystalline forests", "gravitational voids", "magnetic deserts", "bioluminescent swamps"]
    dangers = ["sentient fungi", "electromagnetic creatures", "time distortions", "acid rain",
               "gravity fluctuations", "quantum predators", "void rifts", "mind-eating spores"]
    
    name = random.choice(prefixes) + random.choice(suffixes)
    atmosphere = random.choice(atmospheres)
    terrain = random.choice(terrains)
    danger = random.choice(dangers)
    survival_rating = random.randint(1, 10)
    
    return {
        "name": name,
        "atmosphere": atmosphere,
        "terrain": terrain,
        "danger": danger,
        "survival": survival_rating
    }

def print_planet(planet):
    star = "★" if planet["survival"] >= 7 else "✗"
    print(f"\n{star} PLANET: {planet['name'].upper()}")
    print(f"  Atmosphere: {planet['atmosphere']}")
    print(f"  Terrain: {planet['terrain']}")
    print(f"  Primary Threat: {planet['danger']}")
    print(f"  Survival Rating: {planet['survival']}/10", end="")
    if planet['survival'] >= 8:
        print(" [PARADISE]")
    elif planet['survival'] >= 6:
        print(" [HABITABLE]")
    elif planet['survival'] >= 4:
        print(" [RISKY]")
    else:
        print(" [DEADLY]")

def main():
    print("=" * 50)
    print("   ALIEN PLANET DISCOVERY SYSTEM v1.0")
    print("=" * 50)
    print("Scanning the galaxy for colonization opportunities...")
    
    num_planets = random.randint(5, 8)
    planets = [generate_planet() for _ in range(num_planets)]
    
    for planet in planets:
        print_planet(planet)
    
    best = max(planets, key=lambda p: p["survival"])
    print(f"\n🏆 RECOMMENDED FOR SETTLEMENT: {best['name'].upper()} (Rating: {best['survival']}/10)")

if __name__ == "__main__":
    main()
