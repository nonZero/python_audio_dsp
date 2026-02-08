#!/usr/bin/env python3
"""Distortion effects example — mirrors docs/effects.html#distortion"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
from audio_dsp.effects import (
    fuzz_distortion,
    wavefold_distortion,
    bitcrush_distortion,
    chebyshev_fold_distortion
)
import soundfile as sf

# Generate a test signal (sawtooth synth note)
synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "saw"
synth.filter_cutoff = 2000
audio = synth.synthesize(freq=220, duration=2.0)
sr = 44100

fuzzed = fuzz_distortion(audio, gain=15.0, threshold=0.2, mix=0.9)
sf.write(out("effects_distortion.wav"), fuzzed, sr)
