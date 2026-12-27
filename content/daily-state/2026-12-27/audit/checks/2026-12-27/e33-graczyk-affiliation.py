import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-graczyk-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'Anthropic staffer Michael Graczyk'}


def check(ctx):
    return ctx.require('teortaxestex', r'Michael got a lot of hatred for this', r'Graczyk himself strikes me', r'responding to Anthropic staffer @mgrczyk')


if __name__ == '__main__':
    run_cli(CLAIM, check)
