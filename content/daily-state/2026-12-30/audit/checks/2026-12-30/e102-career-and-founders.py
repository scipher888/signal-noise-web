import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-career-and-founders', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'His site details twenty-seven years at Google building TensorFlow, TPUs, and Gemini before co-founding Discovery Loop in August with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le'}


def check(ctx):
    return ctx.require('jeff', r'Previously, I spent 27 years at Google', r'co-designed and implemented foundational systems and models including Gemini, TensorFlow, TPUs', r'co-founded in August 2026 with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le')


if __name__ == '__main__':
    run_cli(CLAIM, check)
