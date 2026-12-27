import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-reciprocity-view', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': 'Supporters call it fair reciprocity'}


def check(ctx):
    return ctx.need('coinbureau', ctx.find('coinbureau', r'Now the ban goes both ways'), 'The relay describes reciprocity but does not attribute a fairness judgment to supporters.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
