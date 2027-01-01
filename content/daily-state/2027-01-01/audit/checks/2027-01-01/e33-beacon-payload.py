import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-beacon-payload', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'Sift beacons through December thirtieth sent device fingerprints and page titles'}


def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')


if __name__ == '__main__':
    run_cli(CLAIM, check)
