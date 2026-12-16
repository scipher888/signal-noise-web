import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-indicators', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'it shared indicators with other platforms and authorities'}


def check(ctx):
    return ctx.require('russia', r'We’ve shared indicators from the investigation with government authorities and other platforms')


if __name__ == '__main__':
    run_cli(CLAIM, check)
