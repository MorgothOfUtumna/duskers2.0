import random
import game_menu
from amazing_4k_uhd_graphical_user_interface import UserInterface


class GamePlay:
    def __init__(self, r_seed):
        self.titanium_store = 0
        self.locations = None
        self.ex_location = {}
        self.menu_choice = game_menu.GameMenu()
        self.robots = 3
        self.game_ui = UserInterface()
        self.game_status = True
        random.seed(r_seed)

        self.game_commands = {
            'ex': self.explorer,
            'up': self.upgrade,
            'save': self.save,
            'm': self.menu,
        }

    def load_game_screen(self):
        while self.game_status:
            self.game_ui.show_hub_screen(self.robots, self.titanium_store)
            self.game_ui.your_command()
            if (game_cmd := input().lower()) not in self.game_commands:
                self.game_ui.input_error()
                continue
            if game_cmd == 'm':
                self.game_commands[game_cmd]()
                _next = self.menu_choice.action
                if _next == 'main':
                    return
                if _next == 'exit':
                    return 'exit'
                if _next == 'save':
                    self.save()
                continue
            if game_cmd == 'ex':
                self.explorer()
            else:
                self.game_ui.show_help()
                self.exit()

    def explorer(self):
        self.ex_location.clear()
        r = random.randint(1, 9)
        visible_locations = []

        i = 0
        user_input = 's'
        while True:
            if user_input == 'back':
                break
            if user_input == 's':
                if len(self.ex_location) < r:
                    self.game_ui.searching()
                    self.ex_location[i] = {"name": random.choice(self.locations), 'titanium': random.randint(10, 100)}
                    visible_locations.append(i)
                    for n in range(len(visible_locations)):
                        self.game_ui.show_location(n + 1, self.ex_location[n]["name"])
                    i += 1
                    self.game_ui.s_continue()
                    self.game_ui.your_command()
                else:
                    self.game_ui.nothing_in_sight()
                    user_input = input()
                    continue
            try:
                user_input = int(user_input) - 1
            except ValueError:
                if user_input != 's':
                    self.game_ui.input_error()
                user_input = input()
                continue
            if user_input in self.ex_location.keys():
                self.titanium_store += self.ex_location[int(user_input)]["titanium"]
                self.game_ui.deploy_robotos(self.ex_location[user_input]["name"], self.ex_location[user_input]["titanium"])
                del self.ex_location[user_input]
                return
            user_input = input()

    def upgrade(self):
        pass

    def save(self):
        self.game_ui.show_help()
        self.exit()

    def menu(self):
        return self.menu_choice.game_menu_option()

    @staticmethod
    def exit():
        exit(0)
