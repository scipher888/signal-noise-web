import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-rogue-path', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': 'flags a plausible rogue internal deployment path'}


def check(ctx):
    return ctx.require('thezvi', r'highest-risk pathways.*[\s\S]*?Model 7 starting and maintaining a rogue internal deployment', r'not entirely implausible that models may be motivated to do so under some conditions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
