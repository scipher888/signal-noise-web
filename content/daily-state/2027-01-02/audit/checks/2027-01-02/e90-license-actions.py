import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-license-actions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'to use, modify, publish, and publicly display user inputs'}


def check(ctx):
    return ctx.require('grok5', r'Inputs on or through the Service, you grant.*right to SpaceXSI to use, copy, store, modify,.*publish,.*display in public forums')


if __name__ == '__main__':
    run_cli(CLAIM, check)
