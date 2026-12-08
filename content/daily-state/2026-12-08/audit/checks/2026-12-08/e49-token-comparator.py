import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-token-comparator', 'artifact': 'episode', 'type': 'comparison', 'story': 'Hono release', 'quote': 'using fifteen to thirty percent fewer tokens'}


def check(ctx):
    q = ctx.find('honojs', r'used 15[–-]30% fewer tokens than without a framework')
    if q:
        return ctx.fail('honojs', q, 'The savings were measured against building without a framework, not in the preceding CLI versus no-CLI tests.')
    return ctx.need('honojs', None, 'Verify the figure and comparator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
