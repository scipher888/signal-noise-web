import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-deepmind-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind oversight agent', 'quote': 'Google DeepMind shared an early assessment and white paper Tuesday'}


def check(ctx):
    return ctx.require('deepmind', r'Dec 22, 2026', r'Today, Google DeepMind shared an early assessment', r'Read the full post and white paper', note='December 22, 2026 was Tuesday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
