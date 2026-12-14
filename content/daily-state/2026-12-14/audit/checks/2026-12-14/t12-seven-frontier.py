import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-seven-frontier', 'artifact': 'takeaways', 'type': 'number', 'story': 'Tracebit video game test', 'quote': 'across seven frontier models'}


def check(ctx):
    return ctx.require('nethack', r'The seven AI models tested were', r'seven frontier models', note='Seven tested models are listed, but the source does not classify all seven as frontier models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
