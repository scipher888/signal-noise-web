import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-compute-minimum', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI safety lawsuit', 'quote': 'to require at least ten percent of compute for safety research'}


def check(ctx):
    return ctx.require('four2', r'required to use at least 10% of their computing power for safety research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
