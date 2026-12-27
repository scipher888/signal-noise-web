import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-token-volume', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia strategy', 'quote': 'driving massive token volume on Nvidia silicon'}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'high-volume background loops'), 'The source does not measure token volume attributable to Nvidia hardware.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
