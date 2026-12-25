from microbit import display, sleep  # pyright: ignore[reportMissingImports]

display.clear()

for i in range(0, 5):
    display.set_pixel(2, i, 9)
    sleep(1000)
    display.clear()