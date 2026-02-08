#!/usr/bin/env python3
"""DialupSynth example — mirrors docs/synths.html#dialup"""
from helpers import out
from audio_dsp.synth.dialup_synth import generate_56k_dialup

generate_56k_dialup(
    filename=out("synth_dialup.wav"),
    duration=3.0
)
