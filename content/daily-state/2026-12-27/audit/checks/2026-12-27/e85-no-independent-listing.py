import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-no-independent-listing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok claims', 'quote': 'Artificial Analysis has not listed Grok four point eight'}


def check(ctx):
    return ctx.require('spacex', r'We found no Artificial Analysis publication of a Grok 4\.8 result')


if __name__ == '__main__':
    run_cli(CLAIM, check)
