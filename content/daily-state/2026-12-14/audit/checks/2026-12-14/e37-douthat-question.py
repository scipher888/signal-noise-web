import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-douthat-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'Douthat asked whether Anthropic currently holds any model too dangerous or unpredictable to release'}


def check(ctx):
    return ctx.require('superalesha', r'Douthat asked.*Anthropic.*(?:right now|currently).*too dangerous or unpredictable to release')


if __name__ == '__main__':
    run_cli(CLAIM, check)
