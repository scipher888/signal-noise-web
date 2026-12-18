import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-audit-attribution', 'artifact': 'takeaways', 'type': 'objection', 'story': 'AI benchmark audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported technical audit citing public benchmark traces, Hugging Face datasets, and Epoch AI.s November 27, 2026 benchmark review table')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)audit by Hamel Husain and Antaripa Saha|Hamel Husain and Antaripa Saha.s audit') and ctx.art_has(r'(?i)Epoch AI.s (?:rating|review)') else ctx.fail('framing', q, 'Attribute findings to the audit authors and the benchmark verdicts to Epoch AI.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
