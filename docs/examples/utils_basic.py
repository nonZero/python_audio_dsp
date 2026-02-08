#!/usr/bin/env python3
"""Basic utility functions example — mirrors docs/utils.html#basic"""
from helpers import out
from audio_dsp.utils import sine_wave, apply_envelope
import numpy as np
import soundfile as sf

tone = sine_wave(freq=440, duration=1.0, amplitude=0.8)
tone = apply_envelope(tone, sample_rate=44100, fade_duration=0.02)
sf.write(out("utils_basic.wav"), tone, 44100)
