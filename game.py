import time
import random

def log(message):
    print(message)
    time.sleep(0.5)

def randdmg():
    var = random.randint(-2, 2)
    return 1 + var / 10

def show_status(player, enemy):
    log(f"{player.status()} VS {enemy.status()}")

def create_enemy():
    data = random.choices(enemy_pool, weights=[4, 3, 2, 1])[0]
    return Character(*data)

class Character:
    def __init__(self, name, hp, dmg, crit, acc, dodge, score):
        self.name = name
        self.hp = hp
        self.dmg = dmg
        self.crit = crit
        self.acc = acc
        self.dodge = dodge
        self.score = score
    
    def hit_check(self, target):
        hit_rate = max(0.01, min(0.99, self.acc - target.dodge))
        return random.random() <= hit_rate 
       
     
    def crit_check(self):
        if random.random() <= self.crit:
            return 2
        return 1
    
    def take_dmg(self, dmg):
        self.hp = max(0, self.hp - dmg)
    
    def attack(self, target):
        if not self.hit_check(target):
            log(f"Miss! {self.name} attacks {target.name} but did not hit!")
            return
        dmg_output = int(self.dmg * randdmg())
        crit_case = self.crit_check()
        dmg_output *= crit_case
        target.take_dmg(dmg_output)
        if crit_case == 2:
            log(f"Critical! {self.name} attacks {target.name} for {dmg_output} damage!")
        else:
            log(f"{self.name} attacks {target.name} for {dmg_output} damage!")

    def status(self):
        return f"[{self.name}: {self.hp}HP]"

    def is_alive(self):
        return self.hp > 0

def log_result(player, enemy):
    if player.is_alive():
        log(f"Victory! {player.name} defeated {enemy.name}!")
    else:
        log(f"Defeat! {player.name}'s journey has come to an end.")

def claim_reward(player, enemy):
    player.score += enemy.score
    options = random.choices(reward_pool, weights=[4, 4, 4, 4, 1, 1, 1, 1], k = 3)
    i = 1
    for option in options:
        print(f"{i}. {option[0]}")
        i += 1
    while True:
        try:
            player_choice = int(input("Choose your reward number:")) - 1
            if 0 <= player_choice < len(options):
                break
        except:
            pass
        print("Invalid choice, try again.")
    chosen_reward = options[player_choice]
    stat = chosen_reward[1]
    lower = chosen_reward[2]
    upper = chosen_reward[3]
    gain = random.randint(lower, upper)
    current = getattr(player, stat)
    if  stat == 'crit':
        gain = gain / 100
        setattr(player, stat, current + gain)
        log(f"{player.name} {stat} increased to {getattr(player, stat):.2%} (+{gain:.2%})")
    else:
        setattr(player, stat, current + gain)
        log(f"{player.name} {stat} increased to {getattr(player, stat)} (+{gain})")
    
def encounter(player, enemy):
    log(f"A wild {enemy.name} appears!")
    show_status(player, enemy)
    while player.is_alive() and enemy.is_alive():
        player.attack(enemy)
        if enemy.is_alive():
            enemy.attack(player)
        show_status(player, enemy)
    log_result(player, enemy)

player = Character("Hero", 100, 10, 0.1, 0.9, 0.2, 0)
kill_count = 0

enemy_pool = [
    ("Goblin", 20, 6, 0.2, 0.7, 0.4, 10),
    ("Skeleton", 40, 10, 0.1, 0.8, 0.15, 15),
    ("Orc", 100, 12, 0.1, 0.5, 0.1, 40),
    ("Dragon", 200, 40, 0.1, 0.4, 0, 100) 
]

reward_pool = [
    # Common reward
    ['Dmg Up +1~3', 'dmg', 1, 3],
    ['Hp Heal +10~20', 'hp', 10, 20],
    ['Crit Rate Up +0.02~0.04', 'crit', 2, 4],
    ['Extra Score +20~40', 'score', 20, 40],
    # Rare reward
    ['Dmg Up! +3~5', 'dmg', 3, 5],
    ['Hp Heal! +30~50', 'hp', 30, 50],
    ['Crit Rate Up! +0.05~0.10', 'crit', 5, 10],
    ['Extra Score! +50~100', 'score', 50, 100]
]

while(player.is_alive()):
    cur_enemy = create_enemy()
    encounter(player, cur_enemy)
    if player.is_alive():
        claim_reward(player, cur_enemy)
        kill_count += 1
    print("\n" + "="*30 + "\n")
    
log(f"{player.name} was defeated after slaying  {kill_count} monsters.")
log(f"Final Score: {player.score}")
    
