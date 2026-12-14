import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-amodei-answer', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'Amodei answered no'}


def check(ctx):
    return ctx.require('superalesha', r'Dario Amodei', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"')


if __name__ == '__main__':
    run_cli(CLAIM, check)
