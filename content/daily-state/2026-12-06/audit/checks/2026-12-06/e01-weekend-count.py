import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-weekend-count', 'artifact': 'episode', 'type': 'number', 'story': 'Overview', 'quote': 'Two separate debates this weekend'}


def check(ctx):
    return ctx.require('framing', r'two (?:separate )?debates this weekend', note='Two scan topics do not establish when the debates occurred.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
