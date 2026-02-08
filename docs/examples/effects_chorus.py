#!/usr/bin/env python3
"""Chorus effect example — mirrors docs/effects.html#chorus"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
from audio_dsp.effects import chorus
import soundfile as sf

# Generate a clean synth tone
synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "saw"
synth.filter_cutoff = 2000
audio = synth.synthesize(freq=330, duration=3.0)
sr = 44100

lush = chorus(
    audio, sr,
    mix=0.7,
    amount=3.0,
    speed=0.05,
    n_clones=4,
    delay=0.02
)

sf.write(out("effects_chorus.wav"), lush, sr)
