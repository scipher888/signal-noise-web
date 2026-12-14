import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-game-aesthetic-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Astra usage limits', 'quote': "Astra's repetitive game aesthetic"}


def check(ctx):
    return ctx.need(None, None, 'Aesthetic judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
