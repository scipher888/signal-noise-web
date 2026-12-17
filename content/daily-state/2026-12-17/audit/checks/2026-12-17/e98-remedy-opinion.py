import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-remedy-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Four-state lawsuit', 'quote': 'the attorneys general have a real point on transparency, yet their core remedy overreaches'}


def check(ctx):
    return ctx.need(None, None, 'Judgment about proportionality.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
