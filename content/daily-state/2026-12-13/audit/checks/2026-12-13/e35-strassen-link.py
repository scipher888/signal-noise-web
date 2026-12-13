import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-strassen-link', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': "extending Volker Strassen's work on tensors to link complexity theory with number theory"}


def check(ctx):
    return ctx.require('hn', r'builds on Strassen.s asymptotic spectrum of tensors', r'new tools that are seemingly so powerful that they can be applied to complexity theory and number theory alike', note='Both are participant assessments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
