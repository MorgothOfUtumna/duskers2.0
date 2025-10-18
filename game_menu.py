from amazing_4k_uhd_graphical_user_interface import UserInterface


class GameMenu:
    def __init__(self):
        self.action = None
        self.game_ui = UserInterface()
        self.game_menu_actions = [
            "back",
            "main",
            "save",
            "exit"
        ]

    def game_menu_option(self) -> str:
        while True:
            self.game_ui.show_game_menu()
            self.game_ui.your_command()
            result = input().lower()
            if result not in self.game_menu_actions:
                self.game_ui.input_error()
                continue
            self.action = result
            return result
