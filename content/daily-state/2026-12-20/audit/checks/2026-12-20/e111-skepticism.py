import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-skepticism', 'artifact': 'episode', 'type': 'opinion', 'story': 'BSD preprint', 'quote': 'skepticism is the only rational stance until human referees and machine-checked proofs settle it'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'neither human mathematical peer review nor full Clay-level verification is established'), 'The review caveat does not determine the only rational stance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
