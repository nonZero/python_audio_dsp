#!/usr/bin/env python3
"""SuperStackedSynth example — mirrors docs/synths.html#superstacked"""
from helpers import out
from audio_dsp.synth import SuperStackedSynth

synth = SuperStackedSynth()

synth.synthesize(
    base_freq=220,
    duration=3.0,
    num_oscillators=200,
    detune_spread=0.03,
    wave_mix={"saw": 1.0, "square": 0.3},
    output_file=out("synth_superstacked.wav")
)
