#!/usr/bin/env python3
"""Multi-band saturation example — mirrors docs/effects.html#multiband"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
from audio_dsp.effects.multi_band_saturation import process_multi_band
import soundfile as sf

# Generate a rich test signal
synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "saw"
synth.filter_cutoff = 5000
audio = synth.synthesize(freq=110, duration=2.0)
sr = 44100

saturated = process_multi_band(
    audio,
    fs=sr,
    crossovers=[200, 2000],
    drives=[2.0, 5.0, 1.0]
)

sf.write(out("effects_multiband.wav"), saturated, sr)
