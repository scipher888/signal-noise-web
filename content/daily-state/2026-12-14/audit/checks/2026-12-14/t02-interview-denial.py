import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-interview-denial', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'Dario Amodei told 60 Minutes his company holds no model too dangerous or unpredictable to release'}


def check(ctx):
    return ctx.require('superalesha', r'60 Minutes interview with Dario Amodei', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"')


if __name__ == '__main__':
    run_cli(CLAIM, check)
