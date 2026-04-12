
class  Coffee_Machine:
     def __init__(self, given_water,given_milk, given_creme, given_sugar):
         self.water= given_water
         self.milk= given_milk
         self.creme= given_creme
         self.sugar= given_sugar
         self.button = False

     def press_start_machine(self):
        if self.button == False:
          print("the coffee will made in 10 minutes")

     def press_stop_machine(self):
        if self.button == True:
          print("the coffee will be provided to you ")


class Tea(Coffee_Machine):

    def __init__(self, given_water,given_milk, given_creme, given_sugar, tea_leaves):
        super().__init__(given_water, given_milk, given_creme, given_sugar)
        self.tea_leaves = tea_leaves

    def make_tea(self):
        if self.milk > 0 and self.water > 0:
            print("Tea is ready!")

class Latte(Coffee_Machine):
    def __init__(self, given_water,given_milk, given_creme, given_sugar, coffe_beans):
        super().__init__(given_water, given_milk, given_creme, given_sugar)
        self.coffe_beans = coffe_beans

    def make_latte(self):
        if self.milk > 0 and self.water > 0:
            print("Latte is ready!")


my_cup = Tea(5, 10, 16, 20, 70)
my_cup.press_start_machine()
my_cup.make_tea()
my_cup.press_stop_machine()


my_mug = Latte(20, 19, 26, 20, 70)
my_mug.make_latte()
my_mug.press_start_machine()
my_mug.press_stop_machine()


