# Сценарий игры распологается в этом файле.

# Определение персонажей игры. Аргумент color окрашивает имя персонажа.

define e = Character("Эйлин")


# Игра начинается здесь.

label start:

    jump ch01_branchA_01_police_morning

    return
