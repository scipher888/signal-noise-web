import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-freehand-review', 'artifact': 'episode', 'type': 'objection', 'story': 'Freehand', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'benchmark comparisons and runtime normalization are author-reported and not yet peer-reviewed')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:Freehand.{0,150}\bpreprint\b|\bpreprint\b.{0,150}Freehand|Freehand.{0,250}not (?:yet )?peer[- ]reviewed)') else ctx.fail('framing', q, 'Disclose Freehand’s preprint status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
