import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-simultaneous-disclosure', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic disclosures', 'quote': 'Simultaneously, Anthropic co-founder Sam McCandlish disclosed'}


def check(ctx):
    q = ctx.find('anthropic', r'As Sam McCandlish noted earlier, training compute for our models has typically been over-estimated')
    if q:
        return ctx.fail('anthropic', q, 'Kaplan describes the disclosure as earlier, not simultaneous.')
    return ctx.need('sam_mccandlish', ctx.find('sam_mccandlish', r'Anthropic co-founder and Chief Architect'), 'Verify timing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
