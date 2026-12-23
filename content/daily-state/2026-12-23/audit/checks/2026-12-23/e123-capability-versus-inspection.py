import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-capability-versus-inspection', 'artifact': 'episode', 'type': 'comparison', 'story': 'Daily State of AI', 'quote': 'raw capability keeps outrunning what outsiders can actually inspect'}


def check(ctx):
    return ctx.need(None, None, 'No common metric for the two trends is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
