#!/usr/bin/env python3
"""SubtractiveSynth example — mirrors docs/synths.html#subtractive"""
from helpers import out
from audio_dsp.synth import SubtractiveSynth
import soundfile as sf

synth = SubtractiveSynth(sample_rate=44100)
synth.osc_wave = "saw"
synth.filter_type = "lowpass"
synth.filter_cutoff = 800
synth.filter_resonance = 2.0
synth.attack = 0.05
synth.decay = 0.2
synth.sustain = 0.6
synth.release = 0.5
synth.lfo_target = "filter"
synth.lfo_freq = 3.0
synth.lfo_depth = 0.4

audio = synth.synthesize(freq=220, duration=2.0)
sf.write(out("synth_subtractive.wav"), audio, 44100)
