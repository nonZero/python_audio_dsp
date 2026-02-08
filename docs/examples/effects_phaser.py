#!/usr/bin/env python3
"""Phaser/Flanger effect example — mirrors docs/effects.html#phaser"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
from audio_dsp.effects import phaser_flanger
import soundfile as sf

# Generate a clean guitar-like tone
synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "saw"
synth.filter_cutoff = 3000
synth.attack = 0.01
synth.decay = 0.3
synth.sustain = 0.5
synth.release = 0.5
audio = synth.synthesize(freq=330, duration=3.0)
sr = 44100

phased = phaser_flanger(
    audio,
    sample_rate=sr,
    phaser_rate=0.8,
    phaser_depth=0.9,
    phaser_stages=6,
    phaser_mix=0.8,
    flanger_mix=0.0
)

sf.write(out("effects_phaser.wav"), phased, sr)
