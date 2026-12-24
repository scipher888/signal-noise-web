import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-observation-limitation', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'did not observe'}


def check(ctx):
    return ctx.require('metr', r'did not observe agents trying to durably and strategically undermine human control')


if __name__ == '__main__':
    run_cli(CLAIM, check)
