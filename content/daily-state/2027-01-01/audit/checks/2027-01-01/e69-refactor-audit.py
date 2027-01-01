import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-refactor-audit', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'promised a refactor and public audit'}


def check(ctx):
    return ctx.require('spacexsi2', r'committed to refactoring privacy checks and publishing an analytics audit')


if __name__ == '__main__':
    run_cli(CLAIM, check)
