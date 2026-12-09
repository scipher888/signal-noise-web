import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-hardest-problems', 'artifact': 'episode', 'type': 'opinion', 'story': 'Shared AI Agents', 'quote': 'identity, memory, and permissions become the hardest engineering problems'}


def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'The hardest part of building agents has always been getting them to behave the way you want them to'), 'The ranking of these three engineering problems is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
