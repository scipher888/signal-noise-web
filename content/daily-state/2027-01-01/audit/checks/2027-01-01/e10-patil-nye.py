import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-patil-nye', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': "Rahul Patil apologized on X on New Year's Eve"}


def check(ctx):
    return ctx.require('anthropicai', r'@AnthropicAI:.*Rahul Patil', r'I want to personally apologize', r'\(NYE\).*still 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
