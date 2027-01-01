import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-river-leadership', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'River AI, led by former xAI co-founder Igor Babuschkin'}


def check(ctx):
    return ctx.require('drtomslens', r'at River AI, led by Igor Babuschkin \(cofounder of xAI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
