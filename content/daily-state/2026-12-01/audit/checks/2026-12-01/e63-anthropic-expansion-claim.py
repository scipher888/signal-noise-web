import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-anthropic-expansion-claim', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI and Expansion', 'quote': 'Anthropic interviews at fifty-eight companies showed over half of AI uses paid off through expansion rather than layoffs'}


def check(ctx):
    q = ctx.find('mollick', r'When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output')
    if q:
        return ctx.fail('mollick', q, 'The denominator is uses interviewees reported. More output does not establish that layoffs did not also occur.')
    return ctx.need('mollick', None, 'Check the denominator and what the interviews measured.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
