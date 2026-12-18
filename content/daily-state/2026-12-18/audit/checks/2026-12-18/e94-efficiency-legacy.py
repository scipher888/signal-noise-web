import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-efficiency-legacy', 'artifact': 'episode', 'type': 'opinion', 'story': 'NemoChonks', 'quote': 'What lasts from this drop is the parameter efficiency'}


def check(ctx):
    return ctx.need(None, None, 'Prediction about lasting significance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
