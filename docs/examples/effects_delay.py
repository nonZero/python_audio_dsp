#!/usr/bin/env python3
"""Delay effect example — mirrors docs/effects.html#delay"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
from audio_dsp.effects import delay
import soundfile as sf

# Generate a short percussive tone
synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "square"
synth.attack = 0.005
synth.decay = 0.1
synth.sustain = 0.0
synth.release = 0.1
audio = synth.synthesize(freq=440, duration=2.0)
sr = 44100

analog = delay(
    audio, sr,
    delay_time=0.375,
    feedback=0.6,
    mix=0.7,
    mode="analog",
    lp_cutoff=2500,
    flutter_depth=0.01,
    pitch_drift_depth=0.15,
    drive=3.0
)

sf.write(out("effects_delay.wav"), analog, sr)
