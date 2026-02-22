# 引入 Brython 相關模組
from browser import document, timer
import random
import time

# --- 遊戲設定 ---
GAME_DURATION = 30
score = 0
game_active = False
combo = 0
miss_count = 0
is_gold = False  # 是否是金幣目標

# --- 獲取 DOM 元素 ---
game_area = document["brython_div1"]
game_area.style.width = "600px"
game_area.style.height = "400px"
game_area.style.margin = "20px auto"
game_area.style.border = "3px solid #333"
game_area.style.backgroundColor = "#e0e0ff"
game_area.style.position = "relative"
game_area.style.overflow = "hidden"
game_area.style.cursor = "crosshair"

# 分數顯示
score_display = document.createElement("div")
score_display.id = "score_display"
score_display.style.position = "absolute"
score_display.style.top = "10px"
score_display.style.left = "10px"
score_display.style.fontSize = "1.2em"
score_display.style.fontWeight = "bold"
score_display.style.backgroundColor = "rgba(255, 255, 255, 0.7)"
score_display.style.padding = "5px"
game_area <= score_display

# 計時器顯示
timer_display = document.createElement("div")
timer_display.id = "timer_display"
timer_display.style.position = "absolute"
timer_display.style.top = "10px"
timer_display.style.right = "10px"
timer_display.style.fontSize = "1.2em"
timer_display.style.fontWeight = "bold"
timer_display.style.backgroundColor = "rgba(255, 255, 255, 0.7)"
timer_display.style.padding = "5px"
game_area <= timer_display

# 目標元素
target = document.createElement("div")
target.id = "target"
target.style.width = "50px"
target.style.height = "50px"
target.style.backgroundColor = "#ff0000"
target.style.position = "absolute"
target.style.borderRadius = "50%"
target.style.cursor = "pointer"
target.style.transition = "background-color 0.1s, top 0.3s, left 0.3s"
game_area <= target

# 遊戲結束訊息
game_over_msg = document.createElement("div")
game_over_msg.style.position = "absolute"
game_over_msg.style.top = "50%"
game_over_msg.style.left = "50%"
game_over_msg.style.transform = "translate(-50%, -50%)"
game_over_msg.style.backgroundColor = "rgba(0,0,0,0.9)"
game_over_msg.style.color = "white"
game_over_msg.style.padding = "30px"
game_over_msg.style.borderRadius = "10px"
game_over_msg.style.fontSize = "2em"
game_over_msg.style.zIndex = "100"
game_over_msg.style.display = "none"
game_over_msg.style.textAlign = "center"
game_area <= game_over_msg

# --- 遊戲核心邏輯 ---
def move_target():
    global is_gold
    if not game_active:
        return

    max_x = game_area.clientWidth - 50
    max_y = game_area.clientHeight - 50
    min_y = 40

    new_x = random.randint(0, max(0, max_x))
    new_y = random.randint(min_y, max(min_y, max_y))

    # 20% 機率金幣目標
    if random.random() < 0.2:#41423224
        is_gold = True
        target.style.backgroundColor = "#ff0000"  # 金黃色
    else:
        is_gold = False
        target.style.backgroundColor = f"rgb({random.randint(0,255)},{random.randint(0,255)},{random.randint(0,255)})"
#41423224

    target.style.left = f"{new_x}px"
    target.style.top = f"{new_y}px" 

@target.bind("click")
def hit_target(event):
    global score, combo, miss_count
    if not game_active:
        return
#41423240
    if is_gold:
        score += 3
    else:
        score += 1

    combo += 1
    miss_count = 0

    score_display.text = f"分數: {score}（連擊 {combo}）"

    # 連擊 → 目標變小
    current_size = int(target.style.width.replace("px", ""))
    new_size = current_size - 5
    new_size = max(20, new_size)
    target.style.width = f"{new_size}px"
    target.style.height = f"{new_size}px"

    move_target()
    event.stopPropagation()

@game_area.bind("click")
def miss_click(event):
    global miss_count, combo
    if not game_active:
        return

    miss_count += 1
    combo = 0

    # miss → 目標變大
    current_size = int(target.style.width.replace("px", ""))
    new_size = current_size + 5
    new_size = min(150, new_size)
    target.style.width = f"{new_size}px"
    target.style.height = f"{new_size}px"
#41423240


# 新增滑鼠軌跡效果
TRAIL_SIZE = 10
TRAIL_LIFETIME = 300  # 軌跡持續時間

@game_area.bind("mousemove")
def mouse_trail(event):
    if not game_active:
        return

    dot = document.createElement("div")

    dot.style.width = f"{TRAIL_SIZE}px"
    dot.style.height = f"{TRAIL_SIZE}px"
    dot.style.borderRadius = "50%"
    dot.style.position = "absolute"

    # ⭐ 正確計算滑鼠在 game_area 內的位置
    rect = game_area.getBoundingClientRect()
    x = event.clientX - rect.left
    y = event.clientY - rect.top

    dot.style.left = f"{x - TRAIL_SIZE//2}px"
    dot.style.top = f"{y - TRAIL_SIZE//2}px"

    alpha = min(0.2 + combo * 0.05, 0.8)
    dot.style.backgroundColor = f"rgba(255, 200, 0, {alpha})"

    dot.style.pointerEvents = "none"
    dot.style.transition = "opacity 0.3s"

    game_area <= dot

    def fade():
        dot.style.opacity = "0"
    timer.set_timeout(fade, 50)

    def remove():
        dot.remove()
    timer.set_timeout(remove, TRAIL_LIFETIME)
#41423202
def hit_target(event):
    global score, combo, last_hit_time
    if not game_active:
        return

    now = time.time()

    # Combo 判斷
    if now - last_hit_time < 0.8:
        combo += 1
    else:
        combo = 1
    last_hit_time = now

    # 加分
    score += combo
    score_display.text = f"分數: {score} (Combo x{combo})"
#41423202
#41423201
def hit_target(event):
    global score
    if not game_active:
        return

    score += 1
    score_display.text = f"分數: {score}"

    # 球消失
    target.style.opacity = "0"

    # 0.3 秒後移動並淡入
    def respawn():
        move_target()
        target.style.opacity = "1"

    timer.set_timeout(respawn, 300)

    event.stopPropagation()
#41423201
def restart_game(event):
    global score
    game_over_msg.style.display = "none"
    score = 0
    start_game()
    event.stopPropagation()

def check_time():
    global game_active
    remaining = int(game_over_time - time.time())
    if remaining <= 0:
        timer_display.text = "時間: 0s"
        if game_active:
            game_active = False
            game_over_msg.innerHTML = f"遊戲結束！<br>最終分數: {score}"

            restart_btn = document.createElement("button")
            restart_btn.text = "重新開始"
            restart_btn.style.marginTop = "15px"
            restart_btn.style.padding = "10px 20px"
            restart_btn.style.fontSize = "0.7em"
            restart_btn.style.cursor = "pointer"
            restart_btn.bind("click", restart_game)

            game_over_msg <= document.createElement("br")
            game_over_msg <= restart_btn
            game_over_msg.style.display = "block"

            timer.clear_interval(move_interval_handle)
    else:
        timer_display.text = f"時間: {remaining}s"
        timer.set_timeout(check_time, 1000)

def start_game():
    global game_active, game_over_time, move_interval_handle, score, combo, miss_count
    game_active = True
    score = 0
    combo = 0
    miss_count = 0
    score_display.text = "分數: 0"
    timer_display.text = f"時間: {GAME_DURATION}s"
    game_over_time = time.time() + GAME_DURATION
    move_target()
    check_time()
    move_interval_handle = timer.set_interval(move_target, 800)

# 啟動遊戲
start_game()