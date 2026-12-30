import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-cloud-error-code', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic telemetry and retention', 'quote': 'four hundred three Google Cloud blocks'}


def check(ctx):
    return ctx.require('choblin29', r'Google Cloud hits zero-retention accounts with a 403 block on Opus 5\.6', note='403 is an error code, not a count of blocks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
