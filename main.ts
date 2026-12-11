input.onButtonPressed(Button.A, function () {
    basic.showIcon(IconNames.EighthNote)
    music.playMelody("C D E C C D E C E F G R E F G R ", 120)
    basic.clearScreen()
})
input.onButtonPressed(Button.AB, function () {
    for (let index = 0; index < 2; index++) {
        basic.showIcon(IconNames.Happy)
        // 1. část (takt 1-2)
        music.playMelody("C - C - D F E D ", 300)
        music.playMelody("G - G - G A E F ", 300)
        // 2. část (takt 3-4)
        music.playMelody("D - D - D F E D ", 300)
        music.playMelody("C G E D C - - - ", 300)
        basic.clearScreen()
    }
})
input.onButtonPressed(Button.B, function () {
    basic.showIcon(IconNames.Ghost)
    // Úvodní znělka Super Mario
    music.playMelody("E5 E5 R E5 R C5 E5 R ", 500)
    music.playMelody("G5 R R R G4 R R R ", 500)
    // Hlavní motiv - 1. část
    music.playMelody("C5 - - G - - E - ", 500)
    music.playMelody("R A4 R B4 R A#4 A4 R ", 500)
    // Hlavní motiv - 2. část
    music.playMelody("G4 E5 G5 A5 R F5 G5 R ", 500)
    music.playMelody("E5 R C5 D5 B4 R R R ", 500)
    music.playMelody("C5 - - G - - E - ", 500)
    music.playMelody("R A4 R B4 R A#4 A4 R ", 500)
    music.playMelody("G4 E5 G5 A5 R F5 G5 R ", 500)
    music.playMelody("E5 R C5 D5 B4 R R R ", 500)
    basic.clearScreen()
})
