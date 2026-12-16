import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-study-duration', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'eight-month telemetry study'}


def check(ctx):
    return ctx.require('anthropic', r'What eight months of agents at work tells us', r'we sampled agent sessions from each month between March and October')


if __name__ == '__main__':
    run_cli(CLAIM, check)
