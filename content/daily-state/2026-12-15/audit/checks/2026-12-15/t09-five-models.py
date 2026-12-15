import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-five-models', 'artifact': 'takeaways', 'type': 'number', 'story': 'Silent Earth benchmark', 'quote': 'across five frontier models'}


def check(ctx):
    return ctx.require('silent', r'I ran five frontier models across three rounds each')


if __name__ == '__main__':
    run_cli(CLAIM, check)
