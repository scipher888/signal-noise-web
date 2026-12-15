import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-accessibility-upside', 'artifact': 'episode', 'type': 'opinion', 'story': 'Skydive', 'quote': 'the accessibility upside alone is huge'}


def check(ctx):
    return ctx.need(None, None, 'Magnitude of the accessibility benefit is an editorial assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
