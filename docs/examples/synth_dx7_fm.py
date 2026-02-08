#!/usr/bin/env python3
"""DX7FMSynth example — mirrors docs/synths.html#dx7"""
from helpers import out
from audio_dsp.synth import DX7FMSynth
import soundfile as sf

synth = DX7FMSynth()
synth.freq_ratios = [1.0, 2.0, 3.0, 4.0]
synth.mod_indices = [1.0, 2.0, 1.5, 0.5]
synth.feedback = 1.0

audio = synth.synthesize(freq=110, duration=2.0, algorithm=3)
sf.write(out("synth_dx7_fm.wav"), audio, 44100)
