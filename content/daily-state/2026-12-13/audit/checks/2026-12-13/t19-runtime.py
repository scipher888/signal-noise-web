import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-runtime', 'artifact': 'takeaways', 'type': 'number', 'story': 'Offline Ergo demo', 'quote': '93 minutes for a one-page explanation'}


def check(ctx):
    return ctx.require('open', r'A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis\s+took 93 minutes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
