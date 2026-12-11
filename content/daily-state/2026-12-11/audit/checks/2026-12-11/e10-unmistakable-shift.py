import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-unmistakable-shift', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic risk update', 'quote': "Anthropic's shift is unmistakable"}


def check(ctx):
    return ctx.need(None, None, 'Editorial characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
