import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-details-not-yet', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Reaction on X', 'quote': 'he could not share details yet'}


def check(ctx):
    return ctx.require('binji_x', r'Cloudflare CEO came back.*no we can.t give you all the details yet', note='Supports withholding the full details for now, not a claim that he could share nothing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
