import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-cancellation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': "Antinuous's cancellation"}


def check(ctx):
    return ctx.require('antinuous_', r'We.re cancelling our contract with Anthropic both for internal and external use', note='Verifies the announcement, not completion of the cancellation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
