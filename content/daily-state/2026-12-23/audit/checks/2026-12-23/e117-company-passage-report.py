import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-company-passage-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind oversight agent', 'quote': 'an early internal report claiming nearly ninety-nine percent smooth passage'}


def check(ctx):
    return ctx.require('deepmind', r'Google DeepMind shared an early assessment', r'let nearly 99% of actions across Google’s live internal workflows pass uninterrupted', note='The assessment is publicly shared; the workflow sample is internal.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
