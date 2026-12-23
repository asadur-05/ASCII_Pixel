
import pygame
import numpy as np
import time

pygame.init()

# Initialize stereo audio
pygame.mixer.init(
    frequency=44100,
    size=-16,
    channels=2
)

sample_rate = 44100
duration = 2
frequency = 440

t = np.linspace(0, duration, int(sample_rate * duration), False)

# Generate sound
audio = (np.sin(2 * np.pi * frequency * t) * 16000).astype(np.int16)

# Convert mono audio into stereo
stereo_audio = np.column_stack((audio, audio))

sound = pygame.sndarray.make_sound(stereo_audio)

print("Playing sound...")

sound.play()

time.sleep(3)

pygame.quit()
