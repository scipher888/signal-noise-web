import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-norm-building', 'artifact': 'episode', 'type': 'opinion', 'story': 'Research telemetry', 'quote': 'A fourteen-day internal delay is a modest norm-building gesture, not a structural brake'}


def check(ctx):
    return ctx.need('anthropicai', ctx.find('anthropicai', r'For 14 days, a new internal frontier model'), 'The duration is sourced; the characterization of its effect is opinion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
