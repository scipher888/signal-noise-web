import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-six-links-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Strogatz recapped six historic links tying prime numbers to geometry, random matrices, quantum chaos, dynamical systems, and noncommutative geometry'}


def check(ctx):
    return ctx.require('mtslive', r'Strogatz.*(?:six|6) historic.*prime numbers.*geometry.*random matrices.*quantum chaos.*dynamical systems.*noncommutative geometry')


if __name__ == '__main__':
    run_cli(CLAIM, check)
