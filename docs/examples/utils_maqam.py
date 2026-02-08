#!/usr/bin/env python3
"""Maqam scale example — mirrors docs/utils.html#maqamat"""
from helpers import out
from audio_dsp.utils import generate_maqam_frequencies
from audio_dsp.utils import sine_wave, apply_envelope
import numpy as np
import soundfile as sf

rast_freqs = generate_maqam_frequencies(
    maqam_name="Rast",
    num_of_notes=8,
    root_freq=293.66
)

audio = []
for freq in rast_freqs:
    note = sine_wave(freq, duration=0.5)
    note = apply_envelope(note, 44100)
    audio.append(note)

sf.write(out("utils_maqam.wav"), np.concatenate(audio), 44100)
