import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-five-or-six-reports', 'artifact': 'episode', 'type': 'number', 'story': 'Organizational Agents', 'quote': 'around five or six reports'}


def check(ctx):
    return ctx.require('mollick', r'nobody should supervise more than five or six people whose work interlocks', note='Five or six refers to the recommended upper limit for interlocking work.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
