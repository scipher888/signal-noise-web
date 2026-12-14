import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-clever-defense', 'artifact': 'episode', 'type': 'opinion', 'story': 'Tracebit game traps', 'quote': 'the decoy idea is clever defense right now'}


def check(ctx):
    return ctx.need(None, None, 'Subjective evaluation of the defense.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
