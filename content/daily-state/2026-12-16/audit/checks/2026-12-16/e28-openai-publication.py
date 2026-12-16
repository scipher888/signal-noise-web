import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-openai-publication', 'artifact': 'episode', 'type': 'attribution', 'story': 'Adaptive exploits', 'quote': 'OpenAI published research yesterday introducing dynamic weird machine programming'}


def check(ctx):
    return ctx.require('dynamic', r'December 15, 2026\s*Research\s*Security', r'We describe a new exploitation technique, dynamic weird machine programming', note='Yesterday is relative to the stated December 16 edition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
