import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-two-fractures', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI math manuscripts', 'quote': 'That openness exposes two real fractures in automated research'}


def check(ctx):
    return ctx.need(None, None, 'Editorial interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
