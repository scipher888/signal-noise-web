import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-code-comparator', 'artifact': 'episode', 'type': 'comparison', 'story': 'Hono release', 'quote': 'agents wrote thirty to forty percent less code'}


def check(ctx):
    q = ctx.find('honojs', r'With Hono, an agent wrote 30[–-]40% less code.*than without a framework')
    if q:
        return ctx.fail('honojs', q, 'In the episode this follows the CLI tests without identifying the different comparator: Hono versus no framework, not CLI versus no CLI.')
    return ctx.need('honojs', None, 'Verify the figure and comparator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
