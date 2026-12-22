import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-telemetry-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Research telemetry', 'quote': 'Anthropic published internal research telemetry'}


def check(ctx):
    return ctx.require('anthropic222', r'sharing an update on how AI is changing AI research at Anthropic', r'Code changes and training runs are logged automatically')


if __name__ == '__main__':
    run_cli(CLAIM, check)
