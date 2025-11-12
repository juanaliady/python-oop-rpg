from colorama import Fore, Style, init
init(autoreset=True)
import os
import re

class Battlefield:
    
    def start_battle(self, player, monster):
        print(Fore.CYAN + f"A wild {monster.name} appears!")
        
        while player.current_hp > 0 and monster.current_hp > 0:
            os.system('clear')
            print(player.status())
            player.updateCdSkills()

            if monster.current_hp > 0:
                print(monster.status())
            print('\n\n')
            action = input('Choose your action: (a)ttack, (q)uit, (number) Skill: ')

            if action == 'a':
                print(Fore.GREEN + 'You attack the monster!')
                player.attack_target(monster)
                if monster.current_hp <= 0:
                    print('You have defeated the monster!')
                    return 1
            elif action == 'q':
                print('Quitting the game.')
                return -1
            elif re.match(r"[1,2,3]$", action):
                player.skill(action,monster)
            else:
                print('Invalid action. Please choose again.')

            print('The monster attacks you!')

            monster.attack_target(player)

            if player.current_hp <= 0:
                print('You have been defeated by the monster!')
                return 0

            
    