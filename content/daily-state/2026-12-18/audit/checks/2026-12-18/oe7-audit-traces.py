import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-audit-traces', 'artifact': 'episode', 'type': 'objection', 'story': 'Benchmark audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported technical audit citing public benchmark traces, Hugging Face datasets, and Epoch AI.s November 27, 2026 benchmark review table')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Husain and Antaripa Saha published an audit|audit by Hamel Husain and Antaripa Saha') and ctx.art_has(r'(?i)agent traces|public benchmark traces') and ctx.art_has(r'(?i)Epoch AI') else ctx.fail('framing', q, 'Credit the authors and distinguish their trace-based findings from Epoch AI ratings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
