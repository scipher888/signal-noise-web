import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-covered-opus', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic retention terms', 'quote': 'on covered models including Opus 5.6'}


def check(ctx):
    return ctx.require('anthropic2', r'"covered models," including Opus 5\.6')


if __name__ == '__main__':
    run_cli(CLAIM, check)
