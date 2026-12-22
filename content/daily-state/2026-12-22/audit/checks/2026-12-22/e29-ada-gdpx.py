import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-ada-gdpx', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude release', 'quote': 'level with GPT-Ada at thirty-three point six percent'}


def check(ctx):
    return ctx.require('semianalysis_', r'33\.7% on GDPx, level with GPT-Ada at 33\.6%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
