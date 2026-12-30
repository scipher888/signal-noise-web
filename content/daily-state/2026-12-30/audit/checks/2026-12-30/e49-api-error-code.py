import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-api-error-code', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic telemetry and retention', 'quote': 'four hundred API errors'}


def check(ctx):
    return ctx.require('choblin29', r'no-storage deals now hit 400 API errors on Claude Opus 5\.6', note='400 is an API error code in context, not the number of errors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
