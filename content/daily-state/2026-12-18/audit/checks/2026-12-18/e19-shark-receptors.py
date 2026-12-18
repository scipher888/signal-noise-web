import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-shark-receptors', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'an overlooked shark smell-receptor group'}


def check(ctx):
    q = ctx.find('claude', r'Claude found an overlooked group of genes.*might encode a new family of smell receptors')
    if not q:
        return ctx.need('claude', None, 'Need the shark receptor conjecture.')
    return ctx.ok('claude', q) if ctx.art_has(r'(?i)\b(?:conjectures?|candidates?|unconfirmed|hypotheses|possible)\b[^.!?]{0,220}an overlooked shark smell-receptor group') else ctx.fail('claude', q, 'The receptor function is proposed, not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
