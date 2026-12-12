import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-princeton-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tennis showcase', 'quote': 'Princeton researcher Arvind Narayanan'}


def check(ctx):
    return ctx.need('random_walker', ctx.find('random_walker', r'affiliation not independently verified beyond public X profile'), 'The snapshot does not establish the Princeton affiliation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
