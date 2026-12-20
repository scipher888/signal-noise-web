import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-license-stars-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'MITNC license', 'quote': 'Developers pushed a new MITNC-1.0 license excluding Anthropic past 7,500 GitHub stars'}


def check(ctx):
    return ctx.support_or_contradict('mitnc', r'MITNC-1\.0.*except Anthropic.*(?:7,50[1-9]|7,5[1-9]\d|7,[6-9]\d\d|[89],\d{3}|\d{2,},\d{3}) stars', r'\b7\.5k stars\b', 'The repository snapshot gives a rounded count, not evidence of crossing 7,500.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
