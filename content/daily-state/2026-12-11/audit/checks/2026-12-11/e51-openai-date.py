import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-openai-date', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'December tenth'}


def check(ctx):
    return ctx.require('openai', r'December 10, 2026\s*Research\s*Publication')


if __name__ == '__main__':
    run_cli(CLAIM, check)
