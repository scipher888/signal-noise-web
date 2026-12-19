import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-shifting-boundary', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily State of AI', 'quote': 'Across all four stories sits one shifting boundary'}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
