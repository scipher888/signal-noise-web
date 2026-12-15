import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-chen-title', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'OpenAI Alignment Head Kai Chen'}


def check(ctx):
    return ctx.require('openai22', r'By Kai Chen \(Head of Alignment\) and OpenAI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
