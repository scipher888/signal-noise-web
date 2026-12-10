import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-debate-overblown', 'artifact': 'episode', 'type': 'opinion', 'story': 'Interpreting medians', 'quote': 'If you stop at those medians, the resource debate looks overblown'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
