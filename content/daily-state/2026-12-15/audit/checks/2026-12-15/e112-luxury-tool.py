import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-luxury-tool', 'artifact': 'episode', 'type': 'opinion', 'story': 'Skydive', 'quote': 'makes it a luxury tool today'}


def check(ctx):
    return ctx.need(None, None, 'Affordability judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
