import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-grok-vendor-pre-release', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok claims', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'vendor-posted pre-release claims')
    if not ctx.art_has(r'(?s)(?:Musk.s (?:own |posted )?(?:chart|claim)|self[- ]reported|vendor[- ]posted|Musk posted).{0,300}(?:pre[- ]release|unreleased|no public API|not public)|(?:pre[- ]release|unreleased|no public API).{0,300}(?:self[- ]reported|vendor[- ]posted|Musk.s (?:own |posted )?(?:chart|claim))'):
        return ctx.fail('framing', q, 'Identify the Grok chart as vendor-reported and pre-release.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
