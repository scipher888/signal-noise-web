import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-ajax-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Ajax and Odysseus', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported model card and self-reported benchmarks')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Ajax|GAIA|benchmarks?).{0,100}(?:self[- ]reported|author[- ]reported|his team reports)|(?:his team reports|self[- ]reported).{0,100}(?:GAIA|benchmarks?)') else ctx.fail('framing', q, 'Attribute the Ajax results to the authors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
