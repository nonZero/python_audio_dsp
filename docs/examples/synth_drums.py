#!/usr/bin/env python3
"""DrumSynth example — mirrors docs/synths.html#drums"""
from helpers import out
from audio_dsp.synth import DrumSynth
import soundfile as sf
import numpy as np

drums = DrumSynth()

kick = drums.kick(
    length=0.5,
    max_pitch=800,
    min_pitch=40,
    decay_factor=15,
    signal_mix="sine:1.0,fm:0.2"
)

snare = drums.snare(
    length=0.25,
    high_pitch=350,
    low_pitch=180,
    mix=0.6
)

hihat = drums.cymbal(
    length=0.15,
    cutoff=10000,
    mix=0.3
)

pattern = np.concatenate([kick, snare, hihat, hihat])
sf.write(out("synth_drums.wav"), pattern, 44100)
