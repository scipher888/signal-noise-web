import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-willison-self-report', 'artifact': 'episode', 'type': 'objection', 'story': 'Astra usage limits', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported hands-on testing by independent developer Simon Willison')
    return ctx.ok('framing', q) if ctx.art_has(r'Willison.{0,100}(?:author.reported|self.reported|reported.{0,30}(?:his own|his tests)|in his own tests)|independent developer.{0,60}Willison.{0,100}(?:demonstrated|documented)') else ctx.fail('framing', q, 'Identify the examples as Willison’s own hands-on tests, not replicated benchmark results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
