import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-mathematicians-welcome', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'Mathematicians welcomed shorter drafts such as the twenty-one-page Schanuel preprint'}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'its paper is relatively short, 21 pages'), 'The comment establishes neither the commenter’s credentials nor a broader reception among mathematicians.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
