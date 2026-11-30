import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-stricter', 'artifact': 'episode', 'type': 'comparison', 'story': 'Selune', 'quote': 'tackles that same failure with stricter guarantees'}


def check(ctx):
    return ctx.need('iohk_charles', ctx.find('iohk_charles', r'stale context cannot flush'), 'Freshness enforcement does not itself demonstrate less retrying of dead ends than Bottega.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
