import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-opposite-ends', 'artifact': 'episode', 'type': 'comparison', 'story': 'Daily State of AI', 'quote': 'Those two numbers sit at opposite ends'}


def check(ctx):
    return ctx.need(None, None, 'The two figures measure different things: a training-run cost and a weight footprint. The claim supplies no common scale.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
