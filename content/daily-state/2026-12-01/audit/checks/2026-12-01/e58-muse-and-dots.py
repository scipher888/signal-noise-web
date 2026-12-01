import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-muse-and-dots', 'artifact': 'episode', 'type': 'attribution', 'story': 'Organizational Agents', 'quote': "Meta's Muse and OpenAI's dots"}


def check(ctx):
    return ctx.require('mollick', r'personal agents that launched this fall, like Meta.s Muse and OpenAI.s dots: early ambient AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
