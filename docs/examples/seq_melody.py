#!/usr/bin/env python3
"""MelodySequencer example — mirrors docs/sequencers.html#melody"""
from helpers import out
from audio_dsp.sequencer.melody_choice import MelodySequencer

seq = MelodySequencer(bpm=100, base_freq=261.63)

melody = seq.generate_random_melody(length=8)
developed = seq.develop_melody(melody, target_bars=16)
counterpoint = seq.generate_counterpoint(developed, voice_shift=1)

audio = seq.render_voices([developed, counterpoint])
seq.export(out("seq_melody.wav"), duration=30.0)
