import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-tnw-garman', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'The Next Web cited earlier pushback from Amazon cloud chief Matt Garman'}


def check(ctx):
    return ctx.require('snowden', r'Matt Garman, who runs Amazon.s cloud business, has already rejected the nuclear comparison', r'Big Technology Podcast on 9 December')


if __name__ == '__main__':
    run_cli(CLAIM, check)
