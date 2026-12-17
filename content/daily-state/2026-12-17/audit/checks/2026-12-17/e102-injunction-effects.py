import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-injunction-effects', 'artifact': 'episode', 'type': 'comparison', 'story': 'Four-state lawsuit', 'quote': 'Court injunctions slow accountable domestic teams far more effectively than they restrain determined rivals or unmonitored actors abroad'}


def check(ctx):
    return ctx.need(None, None, 'Requires comparative enforcement and outcome evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
