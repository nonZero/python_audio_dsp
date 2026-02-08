#!/usr/bin/env python3
"""TreeSequencer example — mirrors docs/sequencers.html#tree"""
from helpers import out
from audio_dsp.sequencer.tree_composer import TreeSequencer

seq = TreeSequencer(bpm=120, root_freq=261.63)

audio = seq.generate_tree_composition(
    levels=4,
    n_splits=3,
    angle=30.0,
    traversal='depth_first',
    speed_factor=0.5
)

seq.export(out("seq_tree.wav"), duration=10.0)
