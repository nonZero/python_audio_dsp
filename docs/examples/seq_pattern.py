#!/usr/bin/env python3
"""PatternSequencer example — mirrors docs/sequencers.html#unified"""
from helpers import out
from audio_dsp.sequencer import PatternSequencer
from audio_dsp.synth import SubtractiveSynth, DrumSynth
import numpy as np

synth = SubtractiveSynth()
drums = DrumSynth()
kick = drums.kick(length=0.3, max_pitch=800, min_pitch=40)
snare = drums.snare(length=0.2, mix=0.6)
hihat = drums.cymbal(length=0.1, cutoff=10000, mix=0.3)

seq = PatternSequencer(bpm=120)

seq.add_sample("kick", kick)
seq.add_sample("snare", snare)
seq.add_sample("hihat", hihat)

patterns = {
    "kick":  "1000100010001000",
    "snare": "0000100000001000",
    "hihat": "1010101010101010"
}

audio = seq.generate_from_patterns(patterns, duration=4.0)
seq.export(out("seq_pattern.wav"), duration=4.0)
