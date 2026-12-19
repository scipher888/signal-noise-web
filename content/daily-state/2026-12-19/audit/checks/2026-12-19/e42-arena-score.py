import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-arena-score', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Helium', 'quote': 'Arena puts Helium at twelve hundred eighty-four'}


def check(ctx):
    return ctx.require('arena', r'@arena:.*Helium \(xHigh\).*Agent Arena Index with 1284 pts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
