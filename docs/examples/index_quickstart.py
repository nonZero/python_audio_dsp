#!/usr/bin/env python3
"""Quick start example — mirrors docs/index.html quick start section"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
import soundfile as sf

synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "saw"
synth.filter_cutoff = 800
synth.filter_resonance = 2.0

audio = synth.synthesize(freq=220, duration=2.0)
sf.write(out("index_quickstart.wav"), audio, 44100)
