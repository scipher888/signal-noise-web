import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-regulatory-capture', 'artifact': 'episode', 'type': 'opinion', 'story': 'Compute thresholds', 'quote': 'lowering the threshold without clear pass or fail release criteria risks regulatory capture'}


def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'If the regulation does not tell you what passing means, then this is ripe for all manner of regulatory capture'), 'Attributed policy concern; the risk itself is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
