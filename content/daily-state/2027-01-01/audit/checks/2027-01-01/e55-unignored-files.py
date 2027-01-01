import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-unignored-files', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI telemetry', 'quote': 'unignored untracked files'}


def check(ctx):
    return ctx.require('chatgpt', r'untracked files outside \.gitignore')


if __name__ == '__main__':
    run_cli(CLAIM, check)
