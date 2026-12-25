from microbit import display, button_a, button_b, sleep  # pyright: ignore[reportMissingImports]

x = 2
y = 0

while True:
    if button_a.was_pressed() and x > 0: # ブロックを左に移動する
        x -= 1
    elif button_b.was_pressed() and x < 4: # ブロックを右に移動する
        x += 1

    display.clear()
    display.set_pixel(x, y, 9)
    sleep(500)

    y += 1
    if y > 4:
        y = 0