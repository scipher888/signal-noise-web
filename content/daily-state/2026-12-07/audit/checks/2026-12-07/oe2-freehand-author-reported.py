import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-freehand-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Freehand', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'benchmark comparisons and runtime normalization are author-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)author[- ]reported|(?:Freehand|Zeng) (?:authors )?report|(?:the authors|researchers) report.{0,100}(?:benchmark|runtime|rerun|cost)') else ctx.fail('framing', q, 'Attribute the benchmark and runtime findings to the authors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
