import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-deletion-completion', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'deleted collected records'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'Anthropic.*(?:has deleted|completed deletion of).*data', r'Anthropic says it has now terminated the test, removed its code from the app, and are deleting the data', 'Deletion was reported as underway, not complete.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
