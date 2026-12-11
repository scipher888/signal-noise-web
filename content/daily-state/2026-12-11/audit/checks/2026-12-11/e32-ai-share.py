import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-ai-share', 'artifact': 'episode', 'type': 'number', 'story': 'METR review', 'quote': "around eighty percent of October's speedup"}


def check(ctx):
    q = ctx.find('metr', r'We guess that a majority \(perhaps ≈80%\) of the current \(October 2026\) acceleration is due to AI')
    return ctx.need('metr', q, 'The number and month match; determine whether speedup is clearly used for capabilities acceleration rather than individual productivity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
