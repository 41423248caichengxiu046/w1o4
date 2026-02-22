# 引入 Brython 相關模組
from browser import document, timer # document 用於操作 DOM；timer 用於計時器
import random # 用於生成隨機座標和顏色
import time # 用於獲取系統時間，計算遊戲剩餘時間

# --- 遊戲設定 ---
GAME_DURATION = 30 # 遊戲時長 (秒)。定義遊戲的固定參數
score = 0 # 玩家當前分數
game_active = False # 遊戲狀態標誌：True 表示遊戲正在運行，False 表示遊戲結束或未開始
NUM_BALLS = 3#球數目
BALL_SIZE = 50  # 球直徑
ball_intervals = []  # 儲存每顆球的 timer handle
combo = 0
miss_count = 0        # 連續 miss（已在用）
total_miss = 0        # 新增：總 miss 次數
TRAIL_SIZE = 8          #滑鼠軌跡
TRAIL_LIFETIME = 300  # 滑鼠軌跡毫秒


MIN_BALL_SIZE = 20#最小
MAX_BALL_SIZE = 150#最大
SIZE_STEP = 5


# --- 獲取 DOM 元素及初始化 ---
# 獲取主要遊戲區域。程式碼假設 HTML 頁面中存在 id="brython_div1"
game_area = document["brython_div1"]

# 確保遊戲區域具有必要的樣式
# 這些樣式設定了遊戲邊界、背景、大小等，並讓它成為其他元素的絕對定位參考點
game_area.style.width = "600px"
game_area.style.height = "400px"
game_area.style.margin = "20px auto"
game_area.style.border = "3px solid #333"
game_area.style.backgroundColor = "#e0e0ff"
game_area.style.position = "relative" # 關鍵：允許內部元素使用絕對定位
game_area.style.overflow = "hidden" # 確保目標元素不會顯示在邊界外
game_area.style.cursor = "crosshair" # 改變鼠標樣式，提供遊戲感

# 創建分數和時間顯示區 (位於 game_area 內部，使用絕對定位)
# 設計理念：將分數顯示固定在左上角
score_display = document.createElement("div")
score_display.id = "score_display"
score_display.style.position = "absolute" # 相對於 game_area 定位
score_display.style.top = "10px"
score_display.style.left = "10px"
score_display.style.fontSize = "1.2em"
score_display.style.fontWeight = "bold"
score_display.style.backgroundColor = "rgba(255, 255, 255, 0.7)"
score_display.style.padding = "5px"
game_area <= score_display # 將元素添加到 game_area 內

# 設計理念：將計時器顯示固定在右上角
timer_display = document.createElement("div")
timer_display.id = "timer_display"
timer_display.style.position = "absolute" # 相對於 game_area 定位
timer_display.style.top = "10px"
timer_display.style.right = "10px"
timer_display.style.fontSize = "1.2em"
timer_display.style.fontWeight = "bold"
timer_display.style.backgroundColor = "rgba(255, 255, 255, 0.7)"
timer_display.style.padding = "5px"
game_area <= timer_display # 將元素添加到 game_area 內

## 創建目標元素 (玩家需要點擊的對象)
#創建多個球
balls = []
for i in range(NUM_BALLS):
    ball = document.createElement("div")
    ball.style.width = f"{BALL_SIZE}px"
    ball.style.height = f"{BALL_SIZE}px"
    ball.style.borderRadius = "50%"
    ball.style.position = "absolute"
    ball.style.cursor = "pointer"
    ball.style.transition = "all 0.3s"
    game_area <= ball
    balls.append(ball)

# -----------------------------
# 檢查重疊
# -----------------------------
def is_overlapping(x, y, positions):
    for px, py in positions:
        if abs(x - px) < BALL_SIZE and abs(y - py) < BALL_SIZE:
            return True
    return False
# -----------------------------
# 移動球 (不重疊)
# -----------------------------
def move_ball(ball, positions=None):
    if positions is None:
        positions = []

    if not game_active:
        return
    max_x = game_area.clientWidth - BALL_SIZE
    max_y = game_area.clientHeight - BALL_SIZE
    min_y = 40
    attempt = 0
    while True:
        new_x = random.randint(0, max_x)
        new_y = random.randint(min_y, max_y)
        if not is_overlapping(new_x, new_y, positions) or attempt > 100:
            break
        attempt += 1
    positions.append((new_x, new_y))
    ball.style.left = f"{new_x}px"
    ball.style.top = f"{new_y}px"
    ball.style.backgroundColor = f"rgb({random.randint(0,255)}, {random.randint(0,255)}, {random.randint(0,255)})"
    ball.style.opacity = "1"
    
# -----------------------------
# 點擊球：消失→縮小→回彈→發光→重生
# -----------------------------
def create_hit_handler(ball):
    def hit(event):
        global score, combo, miss_count

        if not game_active:
            return

        combo += 1
        miss_count = 0

        #  連擊分數加倍
        gained = combo
        score += gained

        score_display.text = f"分數: {score}｜連擊 x{combo}｜MISS {total_miss}"

        # --- 每連擊一次 → 該顆球變小 ---
        current_size = int(ball.style.width.replace("px", ""))
        new_size = max(MIN_BALL_SIZE, current_size - SIZE_STEP)
        ball.style.width = f"{new_size}px"
        ball.style.height = f"{new_size}px"

        
        # 縮小→回彈→發光
        ball.style.transform = "scale(0.5)"
        ball.style.boxShadow = "0 0 20px yellow"

        def reset_effect():
            ball.style.transform = "scale(1)"
            ball.style.boxShadow = ""
        timer.set_timeout(reset_effect, 200)
        # 消失
        ball.style.opacity = "0"
        # 延長 0.8 秒後重新出現 (不重疊)
        def respawn():
            positions = [(int(b.style.left[:-2]), int(b.style.top[:-2])) for b in balls if b != ball]
            move_ball(ball, positions)

        timer.set_timeout(respawn, 800)

        event.stopPropagation()
    
    return hit

for ball in balls:
    ball.bind("click", create_hit_handler(ball))  

#miss → 變大
@game_area.bind("click")
def miss_click(event):
    global combo, miss_count, total_miss

    if not game_active:
        return

    miss_count += 1
    total_miss += 1
    combo = 0

    # 所有球一起變大
    for ball in balls:
        current_size = int(ball.style.width.replace("px", ""))
        new_size = min(MAX_BALL_SIZE, current_size + SIZE_STEP)
        ball.style.width = f"{new_size}px"
        ball.style.height = f"{new_size}px"

    score_display.text = f"分數: {score}｜連擊 x{combo}｜MISS {total_miss}"


#滑鼠軌跡
@game_area.bind("mousemove")
def mouse_trail(event):
    if not game_active:
        return

    dot = document.createElement("div")

    dot.style.width = f"{TRAIL_SIZE}px"
    dot.style.height = f"{TRAIL_SIZE}px"
    dot.style.borderRadius = "50%"
    dot.style.position = "absolute"

    # 滑鼠位置（相對 game_area）
    rect = game_area.getBoundingClientRect()
    x = event.clientX - rect.left
    y = event.clientY - rect.top

    dot.style.left = f"{x - TRAIL_SIZE//2}px"
    dot.style.top  = f"{y - TRAIL_SIZE//2}px"


    alpha = min(0.2 + combo * 0.05, 0.8)
    dot.style.backgroundColor = f"rgba(255, 200, 0, {alpha})"

    dot.style.pointerEvents = "none"   #超重要：不干擾點擊
    dot.style.transition = "opacity 0.3s"

    game_area <= dot

    # 淡出
    def fade():
        dot.style.opacity = "0"
    timer.set_timeout(fade, 50)

    # 移除
    def remove():
        dot.remove()
    timer.set_timeout(remove, TRAIL_LIFETIME)


# 創建遊戲結束訊息 (初始隱藏，當遊戲結束時才顯示)
game_over_msg = document.createElement("div")
# 使用絕對定位和 transform 將元素精確置中
game_over_msg.style.position = "absolute"
game_over_msg.style.top = "50%"
game_over_msg.style.left = "50%"
game_over_msg.style.transform = "translate(-50%, -50%)"
game_over_msg.style.backgroundColor = "rgba(0, 0, 0, 0.9)"
game_over_msg.style.color = "white"
game_over_msg.style.padding = "30px"
game_over_msg.style.borderRadius = "10px"
game_over_msg.style.fontSize = "2em"
game_over_msg.style.zIndex = "100" # 確保它在最上層
game_over_msg.style.display = "none" # 初始時隱藏
game_over_msg.style.textAlign = "center"
game_area <= game_over_msg


# --- 遊戲核心邏輯 ---



def restart_game(event):
    global score
    for h in ball_intervals:
        timer.clear_interval(h)
    ball_intervals.clear()
    game_over_msg.style.display = "none" # 隱藏結束訊息
    score = 0 # 重置分數
    start_game() # 重新啟動遊戲
    event.stopPropagation()

def check_time():
    """檢查時間並更新計時器 (遊戲循環的關鍵)"""
    global game_active
    
    # 計算剩餘時間
    game_over_time_diff = game_over_time - time.time()
    remaining = int(game_over_time_diff)
    
    if remaining <= 0:
        # 遊戲結束邏輯
        timer_display.text = "時間: 0s"
        if game_active: # 確保只執行一次結束邏輯
            game_active = False
            
            # 停止所有球的移動 timer
            for h in ball_intervals:
                timer.clear_interval(h)
            ball_intervals.clear()
            # 顯示遊戲結束訊息和重新開始按鈕
            game_over_msg.innerHTML = f"遊戲結束！<br>最終分數: {score}"
            
            # 動態創建重新開始按鈕
            restart_btn = document.createElement("button")
            restart_btn.text = "重新開始"
            restart_btn.style.marginTop = "15px"
            restart_btn.style.padding = "10px 20px"
            restart_btn.style.fontSize = "0.7em"
            restart_btn.style.cursor = "pointer"
            restart_btn.bind("click", restart_game) # 綁定重新開始事件
            
            game_over_msg <= document.createElement("br")
            game_over_msg <= restart_btn
            
            game_over_msg.style.display = "block" # 顯示結束訊息
            
            # 停止目標自動移動的計時器
            if "move_interval_handle" in globals():
                timer.clear_interval(move_interval_handle)

            
    else:
        # 遊戲繼續
        timer_display.text = f"時間: {remaining}s"
        # 設置下一次檢查 (遞歸調用，每隔 1000 毫秒/1 秒執行一次)
        timer.set_timeout(check_time, 1000)

# --- 遊戲啟動函數 ---
def start_game():
    """初始化並開始遊戲"""
    #重新開始時要重置大小
    global combo, miss_count, total_miss
    combo = 0
    miss_count = 0
    total_miss = 0

    global game_active, game_over_time, move_interval_handle, score
    
    game_active = True # 設置遊戲為運行狀態
    score = 0
    
    timer_display.text = f"時間: {GAME_DURATION}s"
    
    # 設置遊戲結束的絕對時間點 (當前時間 + 遊戲時長)
    game_over_time = time.time() + GAME_DURATION
    
    # 1. 開始計時器檢查
    check_time()
    
    #重新開始時要重置大小
   

    for ball in balls:
        ball.style.width = f"{BALL_SIZE}px"
        ball.style.height = f"{BALL_SIZE}px"

    
    # 3. 設置目標元素定時自動移動 (每 800 毫秒移動一次，增加挑戰性)
    positions = []
    for ball in balls:
        move_ball(ball, positions)
    #並初始化顯示
    score_display.text = "分數: 0｜連擊 x0｜MISS 0"
    #  每顆球自己定時亂跑（並記住 timer）
    ball_intervals.clear()
    for ball in balls:
        handle = timer.set_interval(
            lambda b=ball: move_ball(
                b,
                [(int(x.style.left[:-2]), int(x.style.top[:-2])) for x in balls if x != b]
            ),
            800
        )
        ball_intervals.append(handle)


     
            
# 遊戲啟動
start_game()




