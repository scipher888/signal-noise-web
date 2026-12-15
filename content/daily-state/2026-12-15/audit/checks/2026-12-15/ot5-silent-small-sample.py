import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-silent-small-sample', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Silent Earth benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'small sample size \(n=3 per condition\)')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:(?:three|3) (?:rounds|runs|trials) (?:per|in each) (?:model per )?condition|each condition ran (?:three|3)|n\s*=\s*3 per condition)') else ctx.fail('framing', q, 'Disclose the small per-condition sample.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
