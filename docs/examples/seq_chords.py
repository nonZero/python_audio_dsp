#!/usr/bin/env python3
"""ChordProgressionSequencer example — mirrors docs/sequencers.html#chords"""
from helpers import out
from audio_dsp.sequencer.stepping_chord_progressions import ChordProgressionSequencer

seq = ChordProgressionSequencer(
    bpm=90,
    root_note='A',
    root_octave=3,
    steps_per_octave=24
)

seq.set_mode('micro_dorian')

audio = seq.generate_stepped_progression(
    start_num=1,
    step_sizes=[2, 3, 5],
    num_steps=16,
    notes_per_chord=4
)

seq.export(out("seq_chords.wav"), duration=16.0)
