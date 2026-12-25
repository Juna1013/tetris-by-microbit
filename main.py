from microbit import display, button_a, button_b, sleep, running_time  # pyright: ignore[reportMissingImports]

x = 2
y = 0
last_fall = running_time()
fall_interval = 1000

game_over_pattern = [
    [1, 0, 0, 0, 1],
    [0, 1, 0, 1, 0],
    [0, 0, 1, 0, 0],
    [0, 1, 0, 1, 0],
    [1, 0, 0, 0, 1],
]

# 5×5マスを初期化
board = []
for row in range(5):
    board_row = []

    for col in range(5):
        board_row.append(False)

    board.append(board_row)

while True:
    if button_a.was_pressed() and (x > 0) and (not board[y][x - 1]): # ブロックを左に移動する
        x -= 1
    elif button_b.was_pressed() and (x < 4) and (not board[y][x + 1]): # ブロックを右に移動する
        x += 1

    now = running_time()
    if now - last_fall >= fall_interval:
        if y < 4 and not board[y + 1][x]: # 1マス下が空いていれば落下、塞がっていれば着地
            y += 1
        else:
            board[y][x] = True

            if all(board[y]): #横1列のブロックがそろったとき
                for col in range(5): # そろった行のLEDを1度消す
                    display.set_pixel(col, y, 0)
                sleep(200)

                for col in range(5): # 再度点灯する
                    display.set_pixel(col, y, 9)
                sleep(200)

                board.pop(y) # 埋まった行を取り除く
                board.insert(0, [False] * 5) # 一番上に空行を追加

            # 次のブロックの落下のために初期化
            x = 2
            y = 0

            if board[y][x]:
                display.clear()
                for row in range(5):
                    for col in range(5):
                        if game_over_pattern[row][col]:
                            display.set_pixel(col, row, 9)
                while True:
                    sleep(1000)

        last_fall = running_time()

    # 保存したブロックと、落下中のブロックを表示
    display.clear()
    for row in range(5):
        for col in range(5):
            if board[row][col]:
                display.set_pixel(col, row, 9)

    display.set_pixel(x, y, 9)
    sleep(20)