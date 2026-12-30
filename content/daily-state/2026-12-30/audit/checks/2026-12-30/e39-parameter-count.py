import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic telemetry and retention', 'quote': 'seventy-eight parameters'}


def check(ctx):
    return ctx.require('kimmonismus', r'Claude sent 78 parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
