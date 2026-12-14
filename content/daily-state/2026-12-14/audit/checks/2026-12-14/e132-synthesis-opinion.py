import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-synthesis-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI math synthesis', 'quote': 'Whether this is a genuine synthesis or a mirage depends on whether humans can distill a readable explanation out of machine-generated formalisms'}


def check(ctx):
    return ctx.need(None, None, 'Judgment about what would qualify as a mathematical synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
