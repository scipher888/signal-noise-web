import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-pages', 'artifact': 'episode', 'type': 'number', 'story': 'Four-state lawsuit', 'quote': 'one-hundred-ten-page federal lawsuit'}


def check(ctx):
    return ctx.require('dummerspast39', r'US states just filed a 110-page federal lawsuit', note='Page count is supported by an X summary only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
