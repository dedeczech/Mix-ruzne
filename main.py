def on_button_pressed_a():
    basic.show_icon(IconNames.EIGHTH_NOTE)
    music.play_melody("C D E C C D E C E F G R E F G R ", 120)
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    for index in range(2):
        basic.show_icon(IconNames.HAPPY)
        # 1. část (takt 1-2)
        music.play_melody("C - C - D F E D ", 300)
        music.play_melody("G - G - G A E F ", 300)
        # 2. část (takt 3-4)
        music.play_melody("D - D - D F E D ", 300)
        music.play_melody("C G E D C - - - ", 300)
        basic.clear_screen()
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    basic.show_icon(IconNames.GHOST)
    # Úvodní znělka Super Mario
    music.play_melody("E5 E5 R E5 R C5 E5 R ", 500)
    music.play_melody("G5 R R R G4 R R R ", 500)
    # Hlavní motiv - 1. část
    music.play_melody("C5 - - G - - E - ", 500)
    music.play_melody("R A4 R B4 R A#4 A4 R ", 500)
    # Hlavní motiv - 2. část
    music.play_melody("G4 E5 G5 A5 R F5 G5 R ", 500)
    music.play_melody("E5 R C5 D5 B4 R R R ", 500)
    music.play_melody("C5 - - G - - E - ", 500)
    music.play_melody("R A4 R B4 R A#4 A4 R ", 500)
    music.play_melody("G4 E5 G5 A5 R F5 G5 R ", 500)
    music.play_melody("E5 R C5 D5 B4 R R R ", 500)
    basic.clear_screen()
input.on_button_pressed(Button.B, on_button_pressed_b)
