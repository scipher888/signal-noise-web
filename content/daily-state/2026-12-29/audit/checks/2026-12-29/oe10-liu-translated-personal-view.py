import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-liu-translated-personal-view', 'artifact': 'episode', 'type': 'objection', 'story': 'Open versus closed', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Translated year-end essay and commentary reflecting an individual DeepSeek kernel engineer')
    return ctx.ok('framing', q) if ctx.art_has(r'Fred Gao[^.!?]{0,100}translat(?:ed|ion)') and ctx.art_has(r'(?:essay by|personal essay from|reflections? (?:by|from))[^.!?]{0,100}Liu Shengyu') else ctx.fail('framing', q, 'Identify Gao’s translation as an individual engineer’s essay, not DeepSeek policy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
