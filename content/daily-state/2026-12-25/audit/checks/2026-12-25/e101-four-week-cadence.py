import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-four-week-cadence', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'a four-week internal cadence'}


def check(ctx):
    return ctx.require('deredleritt3r', r'OpenAI is at a 4-week internal model release cadence', note='Confirms the commentator said it, not the actual cadence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
