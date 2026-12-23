label ch01_branchA_01_police_morning:
    scene bg police day
    "Полицейский участок города Бобруйск"
    "Обычный утро, обычного дня"


    scene bg police vera_ofice_morning
    "Утро, кабинет детектива"

    play sound "sfx/phone/phone_ring_one.mp3" 
    pause 2.0

    show vera neutral at p_left_01
    vera "Детектив Вера Хольм, слушаю..."

    show ray neutral at p_right_01
    ray """
        Детектив, у нас новое ограбление в престижном районе города. Беритесь за расследование и выезжайте на место преступления. Криминалисты уже выехали
    
        Нужно постараться найти пркеступника как можно скорее, чтобы пресса не успела про это узнать. Сумма хищений очень большая, нельзя допустить чтобы у нас были проблемы из-за этого дела
    """

    vera "Вас поняла, выезжаю."

    hide vera neutral
    hide ray neutral

    jump ch01_branchA_02_crime_scene
