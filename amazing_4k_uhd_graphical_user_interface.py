class UserInterface:
    def __init__(self):
        pass

    @staticmethod
    def show_startup():
        print("""+=======================================================================+
  ######*   ##*   ##*  #######*  ##*  ##*  #######*  ######*   #######*
  ##*  ##*  ##*   ##*  ##*       ##* ##*   ##*       ##*  ##*  ##*
  ##*  ##*  ##*   ##*  #######*  #####*    #####*    ######*   #######*
  ##*  ##*  ##*   ##*       ##*  ##* ##*   ##*       ##*  ##*       ##*
  ######*    ######*   #######*  ##*  ##*  #######*  ##*  ##*  #######*
                      (Survival ASCII Strategy Game)
+=======================================================================+""")
        print(f'\n[Play]')
        print(f'[High] Scores')
        print(f'[Help]')
        print(f'[Exit]')

    def robot(self, i) -> None:
        robot = """  $   $$$$$$$   $
  $$$$$     $$$$$
      $$$$$$$    
     $$$   $$$   
     $       $   """
        return '\n'.join('  |'.join(i * [line]) for line in robot.split('\n'))

    @staticmethod
    def your_command():
        print('\nYour command:')

    @staticmethod
    def input_error():
        print("Invalid input")

    @staticmethod
    def nothing_in_sight():
        print("Nothing more in sight.")
        print("        [BACK]")

    @staticmethod
    def s_continue():
        print("\n[s] to continue")

    @staticmethod
    def show_help():
        print("\nComing SOON! Thanks for playing!")

    @staticmethod
    def greeting(user_name):
        print(f'\nGreetings, commander {user_name}')
        print('Are you ready to begin?')
        print('[Yes] [No] Return to Main[Menu]')

    @staticmethod
    def get_user_name():
        print("\nEnter your name")

    @staticmethod
    def ready_now():
        print("How about now.")

    @staticmethod
    def searching():
        print('\nSearching...')

    @staticmethod
    def empty_scoreboard():
        print("No scores to display")
        print("   [Back]")

    @staticmethod
    def show_location(num, loc):
        print(f'[{num}] {loc}')

    @staticmethod
    def deploy_robotos(loc, titanium):
        print("Deploying robots")
        print(f'{loc} explored successfully, with no damage taken')
        print(f'Acquired {titanium} lumps of titanium')

    def show_hub_screen(self, n_robots, titanium=0):
        print(f"""__________(LOG)__________________________________________________(LOG)__________
+==============================================================================+

{self.robot(n_robots)}

+==============================================================================+""")
        print(f"| Titanium: {titanium}".ljust(30), "|".rjust(49))
        print(f"""+==============================================================================+
|                  [Ex]plore                          [Up]grade                |
|                  [Save]                             [M]enu                   |
+==============================================================================+""")

    @staticmethod
    def show_game_menu():
        print("""                          |==========================|
                          |            MENU          |
                          |                          |
                          | [Back] to game           |
                          | Return to [Main] Menu    |
                          | [Save] and exit          |
                          | [Exit] game              |
                          |==========================|""")

    @staticmethod
    def exit_text():
        print("Thanks for playing, bye!")

# UserInterface().show_hub_screen(3)
