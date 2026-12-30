import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-google-projects', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'building TensorFlow, TPUs, and Gemini'}


def check(ctx):
    return ctx.require('jeff', r'Along with many wonderful collaborators, I co-designed and implemented foundational systems and models including Gemini, TensorFlow, TPUs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
