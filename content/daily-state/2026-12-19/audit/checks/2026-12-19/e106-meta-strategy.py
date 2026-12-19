import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-meta-strategy', 'artifact': 'episode', 'type': 'opinion', 'story': 'Muse Glimmer 1.5', 'quote': 'Meta makes the smart strategic bet'}


def check(ctx):
    return ctx.need(None, None, 'Strategic judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
