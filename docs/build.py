#!/usr/bin/env python3
"""
Build script for Python Audio DSP documentation.

Runs all example scripts in docs/examples/, collects generated audio files,
and injects <audio> players into the HTML docs.

Usage:
    python docs/build.py              # Build to docs/_site/
    python docs/build.py --out /tmp   # Build to custom directory
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

DOCS_DIR = Path(__file__).parent
EXAMPLES_DIR = DOCS_DIR / "examples"
DEFAULT_OUT = DOCS_DIR / "_site"

# Files to copy as-is to the output directory
STATIC_EXTENSIONS = {".css", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico"}

# Audio player HTML template injected after <pre data-audio="..."> blocks
AUDIO_PLAYER_TEMPLATE = """
<div class="audio-demo">
    <audio controls preload="metadata" src="audio/{filename}">
        Your browser does not support the audio element.
    </audio>
    <a href="audio/{filename}" download class="audio-download" title="Download audio">
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M8 1v9m0 0L5 7m3 3l3-3M3 13h10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
        Download
    </a>
</div>"""


def run_example(script_path: Path, audio_out: Path, timeout: int = 120) -> tuple:
    """Run a single example script and return (script_name, success, message)."""
    name = script_path.stem
    env = os.environ.copy()
    env["DOCS_AUDIO_OUT"] = str(audio_out)

    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=str(script_path.parent),
            env=env,
        )
        if result.returncode != 0:
            return (name, False, f"Exit code {result.returncode}\n{result.stderr}")
        return (name, True, result.stdout.strip())
    except subprocess.TimeoutExpired:
        return (name, False, f"Timed out after {timeout}s")
    except Exception as e:
        return (name, False, str(e))


def discover_examples(examples_dir: Path) -> list:
    """Find all runnable example scripts (excluding helpers)."""
    scripts = []
    for f in sorted(examples_dir.glob("*.py")):
        if f.name.startswith("_") or f.name == "helpers.py":
            continue
        scripts.append(f)
    return scripts


def inject_audio_players(html_content: str, audio_dir: Path) -> str:
    """Find <pre data-audio="..."> tags and inject audio players after them."""
    # Pattern: <pre data-audio="example_id"> ... </pre>
    # We inject the audio player after the closing </pre> (and its wrapping </div> if present)
    pattern = re.compile(
        r'(<pre\s+data-audio="([^"]+)"[^>]*>.*?</pre>)',
        re.DOTALL
    )

    def replacer(match):
        full_pre = match.group(1)
        audio_id = match.group(2)
        filename = f"{audio_id}.wav"
        audio_file = audio_dir / filename

        if not audio_file.exists():
            print(f"  WARNING: audio file not found for data-audio=\"{audio_id}\": {audio_file}")
            return full_pre

        player_html = AUDIO_PLAYER_TEMPLATE.format(filename=filename)
        return full_pre + player_html

    return pattern.sub(replacer, html_content)


def build(out_dir: Path, max_workers: int = 4, timeout: int = 120):
    """Run the full build pipeline."""
    start = time.time()

    # 1. Clean and create output directory
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)
    audio_out = out_dir / "audio"
    audio_out.mkdir()

    print(f"Building docs to {out_dir}")
    print(f"Audio output: {audio_out}\n")

    # 2. Run example scripts
    scripts = discover_examples(EXAMPLES_DIR)
    print(f"Found {len(scripts)} example scripts")
    print("-" * 50)

    failures = []
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(run_example, s, audio_out, timeout): s
            for s in scripts
        }
        for future in as_completed(futures):
            name, success, msg = future.result()
            status = "OK" if success else "FAIL"
            print(f"  [{status}] {name}")
            if not success:
                failures.append((name, msg))
                print(f"         {msg}")

    if failures:
        print(f"\n{len(failures)} example(s) failed:")
        for name, msg in failures:
            print(f"  - {name}: {msg}")
        sys.exit(1)

    # 3. List generated audio files
    audio_files = sorted(audio_out.glob("*.wav"))
    print(f"\nGenerated {len(audio_files)} audio files:")
    total_size = 0
    for af in audio_files:
        size = af.stat().st_size
        total_size += size
        print(f"  {af.name} ({size // 1024}KB)")
    print(f"  Total: {total_size // 1024}KB")

    # 4. Copy static files and process HTML
    print(f"\nProcessing HTML files...")
    players_injected = 0
    for f in sorted(DOCS_DIR.iterdir()):
        if f.name.startswith("_") or f.name == "build.py" or f.is_dir():
            continue

        dest = out_dir / f.name

        if f.suffix == ".html":
            content = f.read_text(encoding="utf-8")
            before = content
            content = inject_audio_players(content, audio_out)
            count = content.count('class="audio-demo"')
            players_injected += count
            if count > 0:
                print(f"  {f.name}: injected {count} audio player(s)")
            else:
                print(f"  {f.name}: no audio markers found")
            dest.write_text(content, encoding="utf-8")

        elif f.suffix in STATIC_EXTENSIONS or f.suffix == ".css":
            shutil.copy2(f, dest)
            print(f"  {f.name}: copied")

    elapsed = time.time() - start
    print(f"\nBuild complete in {elapsed:.1f}s")
    print(f"  {len(scripts)} examples run")
    print(f"  {len(audio_files)} audio files generated")
    print(f"  {players_injected} audio players injected")
    print(f"  Output: {out_dir}")


def main():
    parser = argparse.ArgumentParser(description="Build Python Audio DSP docs")
    parser.add_argument(
        "--out", type=Path, default=DEFAULT_OUT,
        help=f"Output directory (default: {DEFAULT_OUT})"
    )
    parser.add_argument(
        "--workers", type=int, default=4,
        help="Max parallel workers for running examples (default: 4)"
    )
    parser.add_argument(
        "--timeout", type=int, default=120,
        help="Timeout per example script in seconds (default: 120)"
    )
    args = parser.parse_args()
    build(args.out, max_workers=args.workers, timeout=args.timeout)


if __name__ == "__main__":
    main()
