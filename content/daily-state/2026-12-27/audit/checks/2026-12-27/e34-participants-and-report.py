import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-participants-and-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'joined by Emerald Apple, Da7em, Miles Brundage, and Jeremy Howard, plus an Epoch AI report'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Independent quantitative benchmarking study by Epoch AI'), 'Separate posts and an independent study do not establish participation in the same exchange.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
