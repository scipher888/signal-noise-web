import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-freehand-author-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Minimal agent harnesses', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'benchmark comparisons and runtime normalization are author-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)author[- ]reported|(?:Freehand|Zeng) (?:authors )?report|(?:preprint|researchers|authors) (?:reports?|found|finds?)') else ctx.fail('framing', q, 'Attribute Freehand’s benchmark results to its authors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
