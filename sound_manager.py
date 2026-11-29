import pygame
from pathlib import Path
from settings import MUSIC_VOLUME, SOUND_VOLUME

class SoundManager:
    def __init__(self):
        self.sounds = {}
        self.enabled = False

        self.folder = (
            Path(__file__).resolve().parent
            / "assets" / "sounds"
        )

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()

            self.enabled = True

        except pygame.error:
            self.enabled = False

    def load_sound(self, name, filename):
        if not self.enabled:
            return

        path = self.folder / filename

        if not path.exists():
            return

        try:
            sound = pygame.mixer.Sound(str(path))
            sound.set_volume(SOUND_VOLUME)
            self.sounds[name] = sound

        except pygame.error:
            pass

    def play(self, name):
        if self.enabled and name in self.sounds:
            self.sounds[name].play()

    def play_music(self):
        if not self.enabled:
            return

        for filename in (
            "bus_background.ogg",
            "bus_background.mp3"
        ):
            path = self.folder / filename

            if not path.exists():
                continue

            try:
                pygame.mixer.music.load(str(path))
                pygame.mixer.music.set_volume(
                    MUSIC_VOLUME
                )
                pygame.mixer.music.play(-1)
                return

            except pygame.error:
                continue

    def stop_music(self):
        if self.enabled:
            pygame.mixer.music.stop()