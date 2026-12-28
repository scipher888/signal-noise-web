import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-truth-filters', 'artifact': 'episode', 'type': 'comparison', 'story': 'Riemann eight K and Qwen', 'quote': 'Formal proof assistants like Lean act as ruthless truth filters'}


def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'use Lean to check it against the original statement'), 'The source establishes formal proof checking; the comparison is metaphorical.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
