import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-frontier-refusal', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Grok 5 beta', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'FrontierRSI refusal caveats')
    if not ctx.art_has(r'\bFrontierRSI\b[^.!?]{0,110}\brefus\w*\b|\brefus\w*\b[^.!?]{0,95}\bFrontierRSI\b'):
        return ctx.fail('framing', q, 'Include the rival-refusal caveat specifically for FrontierRSI.')
    return ctx.ok('framing', q, 'FrontierRSI refusal caveat is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
