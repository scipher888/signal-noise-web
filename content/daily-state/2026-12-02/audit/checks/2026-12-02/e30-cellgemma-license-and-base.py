import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-cellgemma-license-and-base', 'artifact': 'episode', 'type': 'qualifier', 'story': 'CellGemma', 'quote': 'CellGemma, released under an Apache 2.0 license on Gemma 4 E4B'}


def check(ctx):
    return ctx.require('deepmind', r'License:\s*Apache 2\.0\b', r'CellGemma is a lightweight, open model built by Google DeepMind on the Gemma 4 E4B architecture')


if __name__ == '__main__':
    run_cli(CLAIM, check)
