import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-bfl-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'FLUNG 8B', 'quote': 'Black Forest Labs, known for Flux image models, debuted FLUNG 8B'}


def check(ctx):
    q = ctx.find('framing', r'Black Forest Labs releases FLUNG 8B')
    return ctx.need('framing', q, 'The release is documented; known for is a reputation claim not established by the product listing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
