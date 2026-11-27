import pygame
import os

_initialized = False
_current_alarm = None


def _ensure_init():
    global _initialized

    if not _initialized:
        try:
            pygame.mixer.init()
            _initialized = True
        except pygame.error as e:
            print(f"Audio initialization error: {e}")
            return False

    return True


def validate_alarm(path):
    if not os.path.isfile(path) or not _ensure_init():
        return False

    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.stop()
        return True
    except pygame.error as e:
        print(f"Audio validation error: {e}")
        return False


def play_alarm(path):
    global _current_alarm

    if not _ensure_init():
        return

    if not os.path.exists(path):
        print(f"ERROR: Alarm file not found: {path}")
        return

    if pygame.mixer.music.get_busy() and _current_alarm == path:
        return

    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load(path)
        pygame.mixer.music.play(-1)

        _current_alarm = path
        print(f"Playing alarm: {path}")

    except pygame.error as e:
        print(f"Audio error: {e}")


def stop_alarm():
    global _current_alarm

    if not _initialized:
        _current_alarm = None
        return

    pygame.mixer.music.stop()
    _current_alarm = None