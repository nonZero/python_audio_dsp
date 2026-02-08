#!/usr/bin/env python3
"""ChipTone example — mirrors docs/synths.html#chiptone"""
from helpers import out
from audio_dsp.synth.chip_tone import (
    generate_kick,
    generate_snare,
    generate_cymbal,
    generate_blip
)
import numpy as np
import soundfile as sf

kick = generate_kick()
snare = generate_snare()
cymbal = generate_cymbal()
blip = generate_blip()

pattern = np.concatenate([kick, snare, cymbal, blip])
pattern = np.clip(pattern, -1, 1)
sf.write(out("synth_chiptone.wav"), pattern, 44100)
