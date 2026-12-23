import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-early-oversight', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind oversight agent', 'quote': 'Google DeepMind reporting early tests of a real-time security oversight agent'}


def check(ctx):
    return ctx.require('framing', r'Google DeepMind shares early assessment of real-time security oversight agent', r'Company-reported early assessment citing Gray Swan AI testing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
