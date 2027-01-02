import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-math-warnings', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': 'twenty-five Fields Medalists plus Terence Tao warning automated math proofs risk eroding conceptual insight and open science'}


def check(ctx):
    return ctx.require('simonw', r'25 Fields Medalists signed A Severe Misalignment of AI in Mathematics', r'primary goal of conceptual understanding and insight', r'Terence Tao also noted that:', r'reverse centuries of traditions of open science', note='These are two reported comments; this does not establish 26 distinct people.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
