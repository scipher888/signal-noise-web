import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-concurrency', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'forty-three thousand concurrent agents'}


def check(ctx):
    q = ctx.find('anthropic', r'our most-used internal agent platform had about 43,000 agents running at any one time')
    return ctx.fail('anthropic', q, 'The source figure is approximate and platform-specific.') if q else ctx.need('anthropic', None, 'Verify precision and scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
