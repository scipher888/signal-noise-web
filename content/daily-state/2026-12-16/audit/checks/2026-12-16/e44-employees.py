import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-employees', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'alongside five thousand three hundred employees'}


def check(ctx):
    return ctx.require('anthropic', r'about 43,000 agents running at any one time, compared with about 5,300 employees')


if __name__ == '__main__':
    run_cli(CLAIM, check)
