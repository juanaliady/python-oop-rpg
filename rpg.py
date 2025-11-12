from model.Entity import Entity
from model.Player import Player
import pickle
import os
import json
from colorama import Fore, Style, init
from service.Battlefield import Battlefield

init(autoreset=True)
 
saveFile = 'save-file.data'
player = None
monster = None
stage = 1
f = None
monster_data = []

def loadGame():
    global player,stage,monster_data
    if os.path.exists(saveFile):
        # Read back from the storage
        with open(saveFile, "rb") as f:
            # Load the object from the file
            storedlist = pickle.load(f)

        stage = storedlist['stage']
        player = Player(name=storedlist['player']['name'])
        player.setAttribute(storedlist['player'])

    else:
        playerName = input('enter player name: ')

        player = Player(name=playerName)

        with open(saveFile, "wb") as f:
            pickle.dump({"player": player.getAttribute(), "stage": 1}, f)

    with open("monsters.json", "r") as f:
        monster_data = json.load(f)

    monster_info = next((item for item in monster_data if item["stage"] == stage), None)

    if monster_info:
        monster = Entity(name=monster_info['data']['name'])
        monster.setAttribute(monster_info['data'])

    return player,monster

def main():
    global monster_data,stage
    player,monster = loadGame()
    
    while True:
        battlefield = Battlefield()
        battle_result = battlefield.start_battle(player, monster)

        if battle_result == 0:
            print(Fore.RED + 'Game Over!')
            # os.remove(saveFile)
            break
        elif battle_result == 1:
            print(Fore.YELLOW + f'You advance to stage {stage}!')
            stage += 1

            player.levelUp()
            
            with open(saveFile, "wb") as f:
                pickle.dump({"player": player.getAttribute(), "stage": stage}, f)

        else:
            break

            

        player.setAttribute({'current_hp': player.hp})    

        monster_info = next((item for item in monster_data if item["stage"] == stage), None)
        monster.setAttribute(monster_info['data'])

if __name__ == '__main__':
    main()






