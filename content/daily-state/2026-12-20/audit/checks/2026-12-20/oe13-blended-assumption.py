import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe13-blended-assumption', 'artifact': 'episode', 'type': 'objection', 'story': 'API costs and quotas', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'blended real cost assumes 95\.2% cached input')
    if not ctx.art_has(r'(?:blend(?:ed)?|estimate)[^.!?]{0,100}(?:95\.2\s*%|ninety[- ]five point two percent) cached input|(?:95\.2\s*%|ninety[- ]five point two percent) cached input[^.!?]{0,100}(?:blend(?:ed)?|estimate)'):
        return ctx.fail('framing', q, 'Tie the blended estimate to the provider’s 95.2% cached-input assumption.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
