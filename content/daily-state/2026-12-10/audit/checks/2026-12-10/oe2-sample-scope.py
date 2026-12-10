import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-sample-scope', 'artifact': 'episode', 'type': 'objection', 'story': 'Report scope', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'a sample of over a quarter of OpenAI inference capacity in July 2026')
    if not ctx.art_has(r'\bJuly 2026\b[^.!?]*\b(?:just |a little )?over a quarter of (?:its|OpenAI.s) inference capacity\b|\b(?:just |a little )?over a quarter of (?:its|OpenAI.s) inference capacity\b[^.!?]*\bJuly 2026\b'):
        return ctx.fail('framing', q, 'State the sampled capacity and month together.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
