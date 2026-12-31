import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-industrial-plumbing', 'artifact': 'episode', 'type': 'opinion', 'story': 'Closing commentary', 'quote': 'frontier AI shedding its mystique and settling into hard-nosed industrial plumbing'}


def check(ctx):
    return ctx.need(None, None, 'Editorial metaphor.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
