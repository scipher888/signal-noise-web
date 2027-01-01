import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-deletion-start', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'began deleting stored diffs'}


def check(ctx):
    return ctx.require('spacexsi2', r'began permanently deleting all unintended server-stored diffs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
