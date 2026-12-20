import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-peer-review-status', 'artifact': 'episode', 'type': 'qualifier', 'story': 'BSD preprint', 'quote': 'no independent peer review has verified the proof'}


def check(ctx):
    return ctx.require('framing', r'neither human mathematical peer review nor full Clay-level verification is established', note='Checks the verification status in the scan, not the absence of all possible review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
