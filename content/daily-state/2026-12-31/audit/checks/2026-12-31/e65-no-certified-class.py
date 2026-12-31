import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-no-certified-class', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'no class certified'}


def check(ctx):
    return ctx.require('anthropic', r'no class has been certified')


if __name__ == '__main__':
    run_cli(CLAIM, check)
