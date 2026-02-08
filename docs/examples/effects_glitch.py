#!/usr/bin/env python3
"""Glitch effect example — mirrors docs/effects.html#glitch"""
from helpers import out
from audio_dsp.synth import DrumSynth
from audio_dsp.effects import glitch
import soundfile as sf
import numpy as np

# Generate a short drum loop as input
drums = DrumSynth()
kick = drums.kick(length=0.25)
snare = drums.snare(length=0.25)
hihat = drums.cymbal(length=0.15)
silence = np.zeros(int(0.1 * 44100))

loop = np.concatenate([kick, silence, hihat, silence, snare, silence, hihat, silence])
sr = 44100

glitched = glitch(loop, sr, n_segments=32, intensity=0.3, loop_length=2.0)

sf.write(out("effects_glitch.wav"), glitched, sr)
