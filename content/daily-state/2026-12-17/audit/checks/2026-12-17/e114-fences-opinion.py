import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-fences-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily State of AI', 'quote': 'institutions keep reaching for fences around weights, training clusters, and model access'}


def check(ctx):
    return ctx.need(None, None, 'Metaphorical editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
