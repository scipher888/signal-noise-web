import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-existing-zero-storage', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'after teams built around zero-storage promises'}


def check(ctx):
    return ctx.require('choblin29', r'has no-storage contracts with hundreds of business clients and cannot ship Opus 5\.6 unless each client applies', note='Unverified example; do not infer this happened to every team.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
