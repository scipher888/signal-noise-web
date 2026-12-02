import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-amazon-opposite-direction', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ergo', 'quote': "Amazon's release heads in the exact opposite direction"}


def check(ctx):
    q = ctx.find('amazon', r'frontier open weight model for software engineering and agentic workflows')
    return ctx.need('amazon', q, '“Exact opposite” is an editorial contrast without a defined comparison axis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
