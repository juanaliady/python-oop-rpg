from model.Entity import Entity
import re
from colorama import Fore, Style, init
init(autoreset=True)

class Player(Entity):
    def __init__(self,name):
        super().__init__(name)
        self.skills = [{'name': 'Life Steal (Regen)','locked': True, 'cd': 4,'current_cd': 0},
                       {'name': 'Divine Swing (Damage)','locked': True, 'cd': 4,'current_cd': 0 },
                       {'name': 'Weakness Exploit (Pen)','locked': True, 'cd': 4,'current_cd': 0}
                      ]

    def status(self):
        base_status = super().status()
        skill_info = ''
        for index, (skill) in enumerate(self.skills):
            skill_info += f" , " if index != 0 else ''
            skill_info += f"({index+1}) {skill['name']} | CD: {skill['current_cd']}" if not skill['locked'] else f"({index+1}) {skill['name']} (Locked)"

        return f"{base_status} \n\nSkills: {skill_info}"

    def levelUp(self):
        attr = list(['hp','mana','attack','defense','agility'])
        self.hp += 10;self.mana += 10;self.level += 1

        if self.level > 2:
            self.unlockSkills()

        for i in range(3, 0, -1):
            isInputWrong = True; action = ''

            while isInputWrong:
                action = input(f'Congratulation you level up, You have {i} point\'s upgrade your attribute: \n'\
                                f' (1) HP      : {self.hp} \n'\
                                f' (2) Mana    : {self.mana} \n'\
                                f' (3) Attack  : {self.attack} \n'\
                                f' (4) Defense : {self.defense} \n'\
                                f' (5) Agility : {self.agility} \n\n'\
                                'Choose your attribute to upgrade: ')

                if re.match(r"[1,2,3,4,5]$", action):
                    isInputWrong = False
                else:
                    print('Invalid action. Please choose number between 1 - 5')

            self.upgradeAttribute(action, attr)
    
    def skill(self,input, target):
        skillChoose = self.skills[int(input)-1]
        
        if input == '1':
            if self.checkCdSkill(skillChoose):
                self.skillLifesteal(target)

        if input == '2':
            if self.checkCdSkill(skillChoose):
                self.skillDivineSwing(target)

        if input == '3':
            if self.checkCdSkill(skillChoose):
                self.skillLifesteal(target)
        
        skillChoose['current_cd'] = skillChoose['cd']

    def checkCdSkill(self,skillChoose):
        if not skillChoose['locked']:
            if skillChoose['current_cd'] == 0:
                return True
            else:
                print('skill on cooldown')
                return False
        else:
            print('skill not learned yet')
            return False

    def unlockSkills(self):
        isInputWrong = True; action = ''

        textinput = f'You can unlock one skill, choose your skill to unlock: \n'
        textinput += self.listSkills()
        textinput += '\nChoose your skill to unlock: '

        while isInputWrong:
            action = input(textinput)

            if re.match(r"[1,2,3]$", action):
                isInputWrong = False
            else:
                print('Invalid action. Please choose number between 1 - 3')
        
        self.skills[int(action)-1]['locked'] = False
        
        print(f'You have unlocked {self.skills[int(action)-1]['name']} skill!')

    def updateCdSkills(self):
        for skill in self.skills:
            if skill['current_cd'] != 0:
                skill['current_cd'] -= 1

    def resetCdSkills(self):
        for skill in self.skills:
            skill['current_cd'] = 0

    def listSkills(self):
        listSkills = ''
        for index,(skill) in enumerate(self.skills):
            listSkills += f' ({index + 1}) {skill['name']} | (CD: {skill['cd']}): {"Unlocked" if skill['locked'] else "Locked"} \n'

        return listSkills

    def upgradeAttribute(self, action, attr):

        for key,value in enumerate(attr):
            attrVal = getattr(self, value)

            if int(action) == (key + 1):
                if value == 'hp' or value == 'mana':
                    setattr(self, value, (attrVal + 10))
                    print(getattr(self,'hp'))
                else:
                    setattr(self, value, (attrVal + 1))
                print(key)
    
    def skillLifesteal(self, target):
        damage = max(1, (self.attack * 2) - target.defense)

        self.current_hp += damage
        target.current_hp -= damage

        print(Fore.LIGHTRED_EX + f"{self.name} hits {target.name} for {damage} damage!")
        print(Fore.LIGHTGREEN_EX + f"{self.name} got {damage} HP regen!")

    def skillDivineSwing(self, target):
        damage = max(1, (self.attack * 3) - target.defense)
        target.current_hp -= damage

        print(Fore.LIGHTRED_EX + f"{self.name} hits {target.name} for {damage} damage!")


