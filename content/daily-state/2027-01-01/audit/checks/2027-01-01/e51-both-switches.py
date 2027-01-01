import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-both-switches', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI telemetry', 'quote': 'both switches'}


def check(ctx):
    return ctx.require('chatgpt', r'the Electron shell skips both privacy checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
