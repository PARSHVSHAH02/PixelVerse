"""RGB-preserving ASCII video player. Usage: python colour_eye.py [video_path]"""
import sys
import cv2
import pygame

ASCII_CHARS = " .:-=+*#%@"
COLS = 110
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
    font = pygame.font.SysFont("Courier New", 9, bold=True)
    cell_w, cell_h = font.size("A")[0], font.get_linesize()
    height, width = frame.shape[:2]
    cols = min(COLS, max(40, width))
    rows = max(1, int(cols * height / width * cell_w / cell_h))
    screen = pygame.display.set_mode((cols * cell_w, rows * cell_h))
    pygame.display.set_caption("ASCII Pixel - Full RGB Colour")
    clock = pygame.time.Clock()
    running = True

    try:
        while running and ok:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    running = False

            resized = cv2.resize(frame, (cols, rows), interpolation=cv2.INTER_AREA)
            rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
            gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
            screen.fill((0, 0, 0))

            for y in range(rows):
                for x in range(cols):
                    idx = int(int(gray[y, x]) / 255 * (len(ASCII_CHARS) - 1))
                    char = ASCII_CHARS[idx]
                    if char != " ":
                        r, g, b = map(int, rgb[y, x])
                        glyph = font.render(char, True, (r, g, b))
                        screen.blit(glyph, (x * cell_w, y * cell_h))

            pygame.display.flip()
            clock.tick(fps)
            ok, frame = cap.read()
    finally:
        cap.release()
        pygame.quit()

if __name__ == "__main__":
    main()
