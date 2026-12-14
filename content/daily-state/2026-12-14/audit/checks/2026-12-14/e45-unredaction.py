import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-unredaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': "an appendix story unredacted at Claude's request"}


def check(ctx):
    return ctx.require('thezvi', r'In the appendix on page 72, they share a story that was previously redacted.*made public at Claude.s request')


if __name__ == '__main__':
    run_cli(CLAIM, check)
