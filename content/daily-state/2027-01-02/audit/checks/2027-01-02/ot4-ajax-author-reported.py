import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-ajax-author-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': "PewDiePie's Ajax-9B release", 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported model card and self-reported benchmarks')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:team.s |author.s )?self[- ]reported benchmarks|(?:Ajax|GAIA).{0,100}(?:author[- ]reported|his team reports)') else ctx.fail('framing', q, 'Identify the Ajax benchmarks as author-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
