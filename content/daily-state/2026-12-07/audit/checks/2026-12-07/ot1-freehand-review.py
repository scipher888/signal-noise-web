import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-freehand-review', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Minimal agent harnesses', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'benchmark comparisons and runtime normalization are author-reported and not yet peer-reviewed')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:Freehand|Microsoft Research).{0,140}(?:\bpreprint\b|not (?:yet )?peer[- ]reviewed)|\bpreprint\b.{0,140}(?:Freehand|Microsoft Research)') else ctx.fail('framing', q, 'Disclose Freehand’s preprint status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
