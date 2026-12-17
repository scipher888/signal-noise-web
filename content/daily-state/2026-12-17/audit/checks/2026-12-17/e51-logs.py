import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-logs', 'artifact': 'episode', 'type': 'number', 'story': 'Four-state lawsuit', 'quote': 'reviewed roughly ten percent of breach logs'}


def check(ctx):
    return ctx.require('dummerspast39', r'fired researcher says the team investigating the incident only read around 10% of the relevant logs', note='This is an attributed allegation about relevant logs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
