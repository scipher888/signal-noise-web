import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-debate-airing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': "debate erupted after CBS aired Ross Douthat's 60 Minutes interview with Anthropic CEO Dario Amodei last night"}


def check(ctx):
    return ctx.require('framing', r'CBS.*60 Minutes.*Ross Douthat.*Dario Amodei.*(?:last night|December 13)', r'debate erupted after')


if __name__ == '__main__':
    run_cli(CLAIM, check)
