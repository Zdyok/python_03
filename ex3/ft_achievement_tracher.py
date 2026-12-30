import random

achievements = [
          "First Steps",
          "Boss Slayer",
          "Master Explorer",
          "Speed Runner",
          "Treasure Hunter",
          "Crafting Genius",
          "World Savior",
          "Coolector Supreme",
          "Untouchable",
          "Strategist",
          "Unstoppable",
          "Sharp Nind",
          "Survivor",
          "Hidden Path finder"]

def gen_player_achievements():
    num = random.randint(3, 8)
    player = set(random.sample(achievements, num))
    return (player)

if __name__ == "__main__":
    print("=== Archievements Tracker System ===\n")
    alice = gen_player_achievements()
    print(f"Player Alice: {alice}")
    bob = gen_player_achievements()
    print(f"Player Bob: {bob}")
    charlie = gen_player_achievements()
    print(f"Player Charlie: {charlie}")
    dylan = gen_player_achievements()
    print(f"Player Dylan: {dylan}")
    total = alice.union(bob, charlie, dylan)  
    print(f"All distinct achievements: {total}\n")
    print(f"common achievements: {alice.intersection(bob, charlie, dylan)}")
    print(f"\nOnly Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}\n")
    print(f"Alice is missing: {total.difference(alice)}")
    print(f"Bob is missing: {total.difference(bob)}")
    print(f"Charlie is missing: {total.difference(charlie)}")
    print(f"Dylan is missing: {total.difference(dylan)}")
