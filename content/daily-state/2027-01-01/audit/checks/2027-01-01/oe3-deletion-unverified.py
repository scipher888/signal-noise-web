import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-deletion-unverified', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic privacy', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'corroborates Sift beacon structure but not @tony_davis_x.s separate post-deletion claim')
    if not ctx.art_has(r'\bTony Davis\b[^.!?]{0,100}\b(?:unverified|self-reported|not independently verified)\b|\b(?:alleged|unverified|self-reported) post-deletion\b'):
        return ctx.fail('framing', q, 'Do not treat the separate post-deletion claim as corroborated by the cache evidence.')
    return ctx.ok('framing', q, 'The post-deletion claim is marked as unverified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
