import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-alignment-paper', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'OpenAI rejecting closed-loop recursive self-improvement in a new alignment paper'}


def check(ctx):
    q = ctx.find('framing', r'Company-reported alignment policy essay')
    return ctx.fail('framing', q, 'The source identifies a policy essay, not a research paper.') if q else ctx.need('framing', None, 'Verify publication type.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
