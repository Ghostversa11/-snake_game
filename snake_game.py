import pygame
import random
import sys

# ── Init ──────────────────────────────────────────────────────────────────────
pygame.init()

# ── Constants ─────────────────────────────────────────────────────────────────
CELL      = 20          # size of each grid cell (px)
COLS      = 30          # grid columns
ROWS      = 24          # grid rows
WIDTH     = COLS * CELL # 600
HEIGHT    = ROWS * CELL # 480
HUD       = 40          # top HUD bar height
FPS       = 12

# Retro neon palette
BG        = (10,  10,  20)
GRID_COL  = (20,  20,  40)
SNAKE_HEAD= (0,  230, 120)
SNAKE_BODY= (0,  180,  90)
FOOD_COL  = (255,  60,  80)
TEXT_COL  = (220, 220, 240)
SCORE_COL = (0,  230, 120)
DEAD_COL  = (255,  60,  80)

# Directions
UP    = ( 0, -1)
DOWN  = ( 0,  1)
LEFT  = (-1,  0)
RIGHT = ( 1,  0)

# ── Helpers ───────────────────────────────────────────────────────────────────
def random_food(snake):
    while True:
        pos = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
        if pos not in snake:
            return pos

def draw_cell(surf, col, row, color, radius=4):
    rect = pygame.Rect(col * CELL + 1, HUD + row * CELL + 1, CELL - 2, CELL - 2)
    pygame.draw.rect(surf, color, rect, border_radius=radius)

# ── Game class ────────────────────────────────────────────────────────────────
class SnakeGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT + HUD))
        pygame.display.set_caption("🐍  Snake")
        self.clock  = pygame.time.Clock()
        self.font_lg = pygame.font.SysFont("monospace", 36, bold=True)
        self.font_sm = pygame.font.SysFont("monospace", 18, bold=True)
        self.reset()

    def reset(self):
        cx, cy = COLS // 2, ROWS // 2
        self.snake     = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = RIGHT
        self.next_dir  = RIGHT
        self.food      = random_food(set(self.snake))
        self.score     = 0
        self.high      = getattr(self, "high", 0)
        self.alive     = True
        self.grow      = False

    # ── Input ──────────────────────────────────────────────────────────────────
    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if e.type == pygame.KEYDOWN:
                if not self.alive:
                    if e.key == pygame.K_SPACE:
                        self.reset()
                    return

                opp = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}
                mapping = {
                    pygame.K_UP: UP,    pygame.K_w: UP,
                    pygame.K_DOWN: DOWN, pygame.K_s: DOWN,
                    pygame.K_LEFT: LEFT, pygame.K_a: LEFT,
                    pygame.K_RIGHT: RIGHT, pygame.K_d: RIGHT,
                }
                if e.key in mapping:
                    new = mapping[e.key]
                    if new != opp[self.direction]:
                        self.next_dir = new

    # ── Update ─────────────────────────────────────────────────────────────────
    def update(self):
        if not self.alive:
            return

        self.direction = self.next_dir
        hx, hy = self.snake[0]
        dx, dy = self.direction
        new_head = (hx + dx, hy + dy)

        # Wall collision
        if not (0 <= new_head[0] < COLS and 0 <= new_head[1] < ROWS):
            self.alive = False
            return

        # Self collision
        if new_head in self.snake:
            self.alive = False
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self.high   = max(self.high, self.score)
            self.food   = random_food(set(self.snake))
        else:
            self.snake.pop()

    # ── Draw ───────────────────────────────────────────────────────────────────
    def draw(self):
        self.screen.fill(BG)

        # Grid lines (subtle)
        for c in range(COLS + 1):
            pygame.draw.line(self.screen, GRID_COL, (c * CELL, HUD), (c * CELL, HUD + HEIGHT))
        for r in range(ROWS + 1):
            pygame.draw.line(self.screen, GRID_COL, (0, HUD + r * CELL), (WIDTH, HUD + r * CELL))

        # Food (pulsing via time)
        fx, fy = self.food
        pulse = abs(pygame.time.get_ticks() % 600 - 300) / 300  # 0..1
        fc = (
            int(FOOD_COL[0]),
            int(FOOD_COL[1] + 60 * pulse),
            int(FOOD_COL[2] + 60 * pulse),
        )
        draw_cell(self.screen, fx, fy, fc, radius=CELL // 2)

        # Snake
        for i, (sx, sy) in enumerate(self.snake):
            color = SNAKE_HEAD if i == 0 else SNAKE_BODY
            draw_cell(self.screen, sx, sy, color, radius=5 if i == 0 else 3)

        # HUD bar
        pygame.draw.rect(self.screen, (15, 15, 30), (0, 0, WIDTH, HUD))
        pygame.draw.line(self.screen, SNAKE_HEAD, (0, HUD), (WIDTH, HUD), 1)

        score_txt = self.font_sm.render(f"SCORE  {self.score:05d}", True, SCORE_COL)
        high_txt  = self.font_sm.render(f"BEST   {self.high:05d}",  True, TEXT_COL)
        ctrl_txt  = self.font_sm.render("WASD / ARROW KEYS", True, GRID_COL)
        self.screen.blit(score_txt, (12, 10))
        self.screen.blit(high_txt,  (200, 10))
        self.screen.blit(ctrl_txt,  (WIDTH - 220, 10))

        # Game-over overlay
        if not self.alive:
            overlay = pygame.Surface((WIDTH, HEIGHT + HUD), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            self.screen.blit(overlay, (0, 0))

            go  = self.font_lg.render("GAME  OVER", True, DEAD_COL)
            sub = self.font_sm.render(f"Score: {self.score}   Best: {self.high}", True, TEXT_COL)
            rst = self.font_sm.render("Press SPACE to restart", True, SCORE_COL)
            cx  = WIDTH // 2

            self.screen.blit(go,  go.get_rect(center=(cx, HEIGHT // 2 - 30)))
            self.screen.blit(sub, sub.get_rect(center=(cx, HEIGHT // 2 + 20)))
            self.screen.blit(rst, rst.get_rect(center=(cx, HEIGHT // 2 + 55)))

        pygame.display.flip()

    # ── Main loop ──────────────────────────────────────────────────────────────
    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    SnakeGame().run()
