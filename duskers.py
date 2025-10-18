import cmd_line_input
from amazing_4k_uhd_graphical_user_interface import UserInterface
from game_scores import ScoreBoard
import game_play

class GameModel:
    def __init__(self):
        self.args = cmd_line_input.parse_arguments()
        self.game_ui = UserInterface()
        self.scores = ScoreBoard()
        self.game = None
        self.status = True
        self.main_menu_options = [
            'play',
            'high',
            'help',
            'exit'
        ]
        self.game_start()

    def game_start(self):
        while self.status:
            self.game = game_play.GamePlay(self.args.seed)
            self.game.locations = self.args.locations.split(",")
            self.game.r_seed = self.args.seed
            self.game_ui.show_startup()
            while True:
                self.game_ui.your_command()
                if (main_menu_cmd := input().lower()) not in self.main_menu_options:
                    self.game_ui.input_error()
                    continue
                method = getattr(self, main_menu_cmd, None)
                method()
                break
            print("Back to the main menu...") # this is a placeholder

    def high(self):
        if not self.scores.get_scores():
            self.game_ui.empty_scoreboard()
        while True:
            if input().lower() != 'back':
                self.game_ui.input_error()
                continue
            break
        return

    def help(self):
        self.game_ui.show_help()
        exit(0)

    def play(self):
        self.game_ui.get_user_name()
        self.game_ui.greeting(input())
        while True:
            self.game_ui.your_command()
            if (ready := input().lower()) not in ['yes', 'no', 'menu']:
                self.game_ui.input_error()
                continue
            if ready == 'menu':
                self.game_ui.show_startup()
                self.game_start()
                break
            if ready == 'no':
                self.game_ui.ready_now()
                continue
            if ready == 'yes':
                break
        self.begin_game()
        exit(0)

    def begin_game(self):
        result = self.game.load_game_screen()
        if result == 'exit':
            self.exit()
        self.game_start()

    def exit(self):
        self.game_ui.exit_text()
        exit(0)


if __name__ == '__main__':
    GameModel()
