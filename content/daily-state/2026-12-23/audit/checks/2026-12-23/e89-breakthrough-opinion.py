import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-breakthrough-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Mistral Discovery', 'quote': 'testing risky ideas, which is how breakthroughs actually happen'}


def check(ctx):
    return ctx.need(None, None, 'Editorial generalization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
