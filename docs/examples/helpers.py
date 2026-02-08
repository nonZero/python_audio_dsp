"""Shared helpers for docs example scripts."""
import os

SAMPLE_RATE = 44100

def output_dir():
    """Return the output directory for generated audio files."""
    d = os.environ.get("DOCS_AUDIO_OUT", os.path.join(os.path.dirname(__file__), "..", "_site", "audio"))
    os.makedirs(d, exist_ok=True)
    return d

def out(filename):
    """Return full path for an output file."""
    return os.path.join(output_dir(), filename)
