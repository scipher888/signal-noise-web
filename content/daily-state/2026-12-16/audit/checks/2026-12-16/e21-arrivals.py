import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-arrivals', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'at least fifteen reaching Russia'}


def check(ctx):
    return ctx.require('russia', r'at least 15 (?:recruits )?were recorded as having arrived in Russia', note='This is a count from reviewed records.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
