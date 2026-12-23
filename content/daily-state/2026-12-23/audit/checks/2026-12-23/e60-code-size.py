import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-code-size', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'hundreds of thousands of lines of open-source C++ and Python simulation code'}


def check(ctx):
    return ctx.require('anthropic', r'a code package, hundreds of thousands of lines of C\+\+ and Python', r'We.re making the code public')


if __name__ == '__main__':
    run_cli(CLAIM, check)
