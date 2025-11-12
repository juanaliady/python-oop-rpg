from colorama import Fore, Style, init
init(autoreset=True)

class Entity:
    def __init__(self, name):
        self.name = name
        self.level = 1
        self.hp = 100
        self.current_hp = self.hp
        self.mana = 100
        self.attack = 10
        self.defense = 10
        self.agility = 10
        self.skills = []

    def tell(self):
        print('\n{0}\'s Attributes: '.format(self.name))
        print(' Level : {0}\n' \
        ' HP: {1}\n'\
        ' Mana: {2}\n'\
        ' Atttack: {3}\n'\
        ' Defense: {4}\n'\
        ' Agility: {5}'.format(self.level,self.hp,self.mana,self.attack,self.defense,self.agility))
    
    def status(self):
        return f"\n{self.name} | {self.hp_bar()} | ATK: {self.attack} | DEF: {self.defense}"

    def getAttribute(self):
        return {'name': self.name,
                'level': self.level,
                'hp': self.hp,
                'mana': self.mana,
                'attack': self.attack,
                'defense': self.defense,
                'agility': self.agility,
                'skills': self.skills}
    
    def setAttribute(self, data: dict):
        for key,value in data.items():
            setattr(self, key, value)

            if key == 'hp':
                self.current_hp = value
    
    def attack_target(self, target):
        damage = max(1, self.attack - target.defense)
        target.current_hp -= max(0,damage)
        print(Fore.GREEN + f"{self.name} hits {target.name} for {damage} damage!")

    def hp_bar(self, bar_length=20):
        """Return a visual HP bar."""

        hp_percent = self.current_hp / self.hp * 100
        background_bar = Fore.LIGHTRED_EX if hp_percent < 30 else Fore.LIGHTYELLOW_EX if hp_percent < 70 else Fore.GREEN
        
        filled_length = int(hp_percent / 100 * bar_length)

        filled = background_bar+ "█" * filled_length + Style.RESET_ALL 
        empty = Fore.LIGHTBLACK_EX + "-" * (bar_length - filled_length)
        hp = Fore.RESET + f"{self.current_hp} HP"

        return f"[{filled}{empty}] {hp}"


