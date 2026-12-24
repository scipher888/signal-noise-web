import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-salio-affiliation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Ada showcase', 'quote': 'unverified commentator Salio'}


def check(ctx):
    return ctx.require('mr_salio', r'External X commentator; affiliation unverified beyond public handle')


if __name__ == '__main__':
    run_cli(CLAIM, check)
