#!/usr/bin/env python3
"""Filter effect example — mirrors docs/effects.html#filter"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
from audio_dsp.effects import filter
import soundfile as sf

# Generate a bright test signal
synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "saw"
synth.filter_cutoff = 8000
audio = synth.synthesize(freq=220, duration=2.0)
sr = 44100

filtered = filter(
    audio,
    sample_rate=sr,
    cutoff=800,
    resonance=2.5,
    filter_type="lowpass"
)

sf.write(out("effects_filter.wav"), filtered, sr)
