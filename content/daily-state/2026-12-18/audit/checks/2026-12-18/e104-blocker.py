import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-blocker', 'artifact': 'episode', 'type': 'opinion', 'story': 'EmbeddingGemma', 'quote': 'solves the actual deployment blocker'}


def check(ctx):
    return ctx.need(None, None, 'Opinion about which deployment constraint is decisive and whether it is solved.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
