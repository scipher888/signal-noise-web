import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-checker-motivation', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'driving interest in formally verified checkers like con-leche'}


def check(ctx):
    return ctx.require('hn', r'soundness bugs in the past, providing the motivation to develop a proven-correct proof checker', r'con-leche, the formally verified lean 4 kernel')


if __name__ == '__main__':
    run_cli(CLAIM, check)
