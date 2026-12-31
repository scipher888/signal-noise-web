import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-million-target', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'targeting one million coding examples'}


def check(ctx):
    return ctx.require('ric_rtp', r'One project aimed to pull 1 million step-by-step coding examples out of Claude')


if __name__ == '__main__':
    run_cli(CLAIM, check)
