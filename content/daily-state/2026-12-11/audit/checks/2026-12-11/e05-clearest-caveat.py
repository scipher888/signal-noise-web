import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-clearest-caveat', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic risk update', 'quote': 'the clearest caveat of the day'}


def check(ctx):
    return ctx.need(None, None, 'Editorial ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
