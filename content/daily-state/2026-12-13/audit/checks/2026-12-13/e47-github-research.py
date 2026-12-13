import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-github-research', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'OpenAI pushed research onto GitHub'}


def check(ctx):
    return ctx.require('openai2', r'GitHub - openai/math', r'This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
