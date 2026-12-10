import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-wharton-title', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Mollick commentary', 'quote': 'Wharton professor Ethan Mollick'}


def check(ctx):
    return ctx.need('emollick', ctx.find('emollick', r'Independent academic commentator \(@emollick, Wharton\)'), 'The source identifies the affiliation but not the professor title.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
