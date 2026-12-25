from microbit import display, button_a, button_b, sleep, running_time  # pyright: ignore[reportMissingImports]

x = 2
y = 0
last_fall = running_time()
fall_interval = 1000

while True:
    if button_a.was_pressed() and x > 0: # ブロックを左に移動する
        x -= 1
    elif button_b.was_pressed() and x < 4: # ブロックを右に移動する
        x += 1

    now = running_time()
    if now - last_fall >= fall_interval:
        y += 1
        if y > 4:
            y = 0
        last_fall = now

    display.clear()
    display.set_pixel(x, y, 9)
    sleep(20)