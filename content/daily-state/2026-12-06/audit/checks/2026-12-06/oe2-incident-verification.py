import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-incident-verification', 'artifact': 'episode', 'type': 'objection', 'story': 'Agent security', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)(?:Perplexity|Bedrock|incident).{0,400}\b(?:not independently (?:verified|confirmed|replicated)|independently unverified)\b'):
        return ctx.fail('framing', q, 'The incident requires an explicit independent-verification caveat.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
