import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-four-states', 'artifact': 'episode', 'type': 'number', 'story': 'Safety departures', 'quote': 'newly detailed sworn declarations in the four-state attorneys general lawsuit'}


def check(ctx):
    return ctx.require('safety', r'In a lawsuit four state attorneys general filed mid-December.*plaintiffs included sworn declarations')


if __name__ == '__main__':
    run_cli(CLAIM, check)
