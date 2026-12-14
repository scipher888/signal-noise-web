import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-cpp-line-count', 'artifact': 'episode', 'type': 'number', 'story': 'Astra usage limits', 'quote': 'a sixteen-hundred-line C++ animation engine'}


def check(ctx):
    return ctx.require('simonw', r'1,?600.line C\+\+ animation engine')


if __name__ == '__main__':
    run_cli(CLAIM, check)
