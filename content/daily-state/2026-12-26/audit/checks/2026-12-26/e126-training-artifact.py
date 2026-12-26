import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-training-artifact', 'artifact': 'episode', 'type': 'opinion', 'story': 'Multi-agent drift', 'quote': 'suggests overt malice is mostly a training artifact'}


def check(ctx):
    return ctx.need(None, None, 'Causal interpretation, not a demonstrated result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
