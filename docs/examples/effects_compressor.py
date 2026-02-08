#!/usr/bin/env python3
"""Compressor effect example — mirrors docs/effects.html#compressors"""
from helpers import out
from audio_dsp.synth import DrumSynth
from audio_dsp.effects import compress
import soundfile as sf
import numpy as np

# Generate a drum pattern as input
drums = DrumSynth()
kick = drums.kick(length=0.3)
snare = drums.snare(length=0.2)
hihat = drums.cymbal(length=0.1)
silence = np.zeros(int(0.05 * 44100))

pattern = np.concatenate([
    kick, silence, hihat, silence,
    snare, silence, hihat, silence,
    kick, silence, hihat, silence,
    snare, silence, hihat, silence,
])
sr = 44100

compressed = compress(
    pattern, sr,
    mode="transparent",
    threshold=-18.0,
    ratio=3.0,
    attack=0.01,
    release=0.1,
    output_gain=3.0
)

sf.write(out("effects_compressor.wav"), compressed, sr)
