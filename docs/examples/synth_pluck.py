#!/usr/bin/env python3
"""PluckSynth example — mirrors docs/synths.html#pluck"""
from helpers import out
from audio_dsp.synth.pluck import generate_string_pluck

generate_string_pluck(
    output_file=out("synth_pluck.wav"),
    length=2.0,
    frequency=329.63,
    damping=0.3,
    brightness=0.7,
    pluck_position=0.2
)
