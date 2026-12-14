import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-six-links-count', 'artifact': 'episode', 'type': 'number', 'story': 'AI math synthesis', 'quote': 'six historic links tying prime numbers to geometry, random matrices, quantum chaos, dynamical systems, and noncommutative geometry'}


def check(ctx):
    return ctx.require('mtslive', r'(?:six|6) historic(?:al)? (?:links|connections).*prime numbers.*geometry.*random matrices.*quantum chaos.*dynamical systems.*noncommutative geometry')


if __name__ == '__main__':
    run_cli(CLAIM, check)
