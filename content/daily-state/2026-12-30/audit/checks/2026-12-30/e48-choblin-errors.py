import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-choblin-errors', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'Choblin claimed zero-retention accounts hit four hundred API errors and four hundred three Google Cloud blocks'}


def check(ctx):
    return ctx.require('choblin29', r'Companies that negotiated no-storage deals now hit 400 API errors on Claude Opus 5\.6 unless', r'Google Cloud hits zero-retention accounts with a 403 block on Opus 5\.6 until', note='400 and 403 are error codes, not counts; both are unverified claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
