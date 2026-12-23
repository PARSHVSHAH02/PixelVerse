"""Grayscale ASCII video player. Usage: python eye.py [video_path]"""
import sys
import cv2
import pygame

ASCII_CHARS = " .:-=+*#%@"
COLS = 140
VIDEO_PATH = sys.argv[1] if len(sys.argv) > 1 else "eye.mp4"

def main():
    cap = cv2.VideoCapture(VIDEO_PATH)
    if not cap.isOpened():
        raise SystemExit(f"Error: cannot open video: {VIDEO_PATH}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    if not fps or fps <= 0:
        fps = 30

    ok, frame = cap.read()
    if not ok:
        cap.release()
        raise SystemExit("Error: video contains no readable frames.")

    pygame.init()
    font = pygame.font.SysFont("Courier New", 10, bold=True)
    cell_w, cell_h = font.size("A")[0], font.get_linesize()
    height, width = frame.shape[:2]
    cols = min(COLS, max(40, width))
    rows = max(1, int(cols * height / width * cell_w / cell_h))
    screen = pygame.display.set_mode((cols * cell_w, rows * cell_h))
    pygame.display.set_caption("ASCII Pixel - Grayscale")
    clock = pygame.time.Clock()
    running = True

    try:
        while running and ok:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    running = False

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            small = cv2.resize(gray, (cols, rows), interpolation=cv2.INTER_AREA)
            small = cv2.normalize(small, None, 0, 255, cv2.NORM_MINMAX)
            screen.fill((0, 0, 0))

            for y in range(rows):
                for x in range(cols):
                    idx = int(int(small[y, x]) / 255 * (len(ASCII_CHARS) - 1))
                    char = ASCII_CHARS[idx]
                    if char != " ":
                        glyph = font.render(char, True, (235, 235, 235))
                        screen.blit(glyph, (x * cell_w, y * cell_h))

            pygame.display.flip()
            clock.tick(fps)
            ok, frame = cap.read()
    finally:
        cap.release()
        pygame.quit()

if __name__ == "__main__":
    main()
