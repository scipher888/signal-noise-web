import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-seven-days', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI telemetry', 'quote': 'seven-day local checkpoints'}


def check(ctx):
    return ctx.require('chatgpt', r'Seven-day local checkpoints:')


if __name__ == '__main__':
    run_cli(CLAIM, check)
