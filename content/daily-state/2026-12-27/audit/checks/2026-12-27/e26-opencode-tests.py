import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-opencode-tests', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia strategy', 'quote': 'inside OpenCode with test suites'}


def check(ctx):
    return ctx.require('nvidia2', r'dropped that same Nano model into OpenCode with access to npm test and swift test')


if __name__ == '__main__':
    run_cli(CLAIM, check)
