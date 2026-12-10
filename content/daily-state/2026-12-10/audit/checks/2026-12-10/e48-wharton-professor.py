import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-wharton-professor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Efficiency comparisons', 'quote': 'Wharton professor Ethan Mollick'}


def check(ctx):
    return ctx.need('emollick', ctx.find('emollick', r'Independent academic commentator \(@emollick, Wharton\)'), 'Wharton affiliation is stated; professor title is not.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
