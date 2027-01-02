import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-opt-out', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'logged-in accounts can opt out of training'}


def check(ctx):
    return ctx.require('grok5', r'When logged into our Service, you can select whether or not you want us to use your User Content to improve our products and services and train our models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
