import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-frontier-refusal', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok five', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'FrontierRSI refusal caveats')
    if not ctx.art_has(r'\bFrontierRSI\b[^.!?]{0,110}\b(?:refus\w*|Claude refused)\b|\b(?:refus\w*|Claude refused)\b[^.!?]{0,100}\bFrontierRSI\b'):
        return ctx.fail('framing', q, 'Carry the benchmark-specific rival refusal caveat.')
    return ctx.ok('framing', q, 'FrontierRSI refusal caveat is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
