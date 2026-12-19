import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-hydrogen-age', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Helium', 'quote': 'month-old Gemini 4 Hydrogen'}


def check(ctx):
    return ctx.require('gemini2', r'Gemini 4 Hydrogen \(launched just a month ago\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
