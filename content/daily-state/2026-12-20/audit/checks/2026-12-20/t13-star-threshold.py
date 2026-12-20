import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-star-threshold', 'artifact': 'takeaways', 'type': 'number', 'story': 'MITNC license', 'quote': 'past 7,500 GitHub stars'}


def check(ctx):
    return ctx.support_or_contradict('mitnc', r'\b(?:7,50[1-9]|7,5[1-9]\d|7,[6-9]\d\d|[89],\d{3}|\d{2,},\d{3}) stars\b', r'\b7\.5k stars\b', 'A rounded 7.5k display is insufficient for a strict greater-than claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
