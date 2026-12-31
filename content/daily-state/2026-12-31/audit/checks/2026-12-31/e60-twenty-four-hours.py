import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-twenty-four-hours', 'artifact': 'episode', 'type': 'number', 'story': 'Claude telemetry', 'quote': 'over the last twenty-four hours'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Filed December 30, 2026'), 'A calendar date does not establish a rolling 24-hour window.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
