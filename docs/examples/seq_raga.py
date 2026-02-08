#!/usr/bin/env python3
"""RagaSequencer example — mirrors docs/sequencers.html#raga (legacy API)"""
from helpers import out
from audio_dsp.sequencer.raga_generator import (
    choose_raga,
    generate_fractal_rhythm,
    generate_random_core_pattern,
    select_next_note
)
from audio_dsp.synth import SubtractiveSynth
import numpy as np
import soundfile as sf

raga = choose_raga()

core = generate_random_core_pattern(length=5)
rhythm = generate_fractal_rhythm(core, depth=4, randomness=0.15)

synth = SubtractiveSynth()
synth.osc_wave = "sine"
synth.attack = 0.1
synth.release = 0.3

base_freq = 220
current_note = raga['intervals'][0]
melody_audio = []

for beat in rhythm:
    if beat == 1:
        freq = base_freq * (2 ** (current_note / 12))
        note = synth.synthesize(freq, 0.25)
        current_note = select_next_note(current_note, raga['intervals'])
    else:
        note = np.zeros(int(0.25 * 44100))
    melody_audio.append(note)

sf.write(out("seq_raga.wav"), np.concatenate(melody_audio), 44100)
