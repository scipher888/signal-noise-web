import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-economic-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic public survey', 'quote': 'Seventy-six percent describing personal finances said AI helped them, yet over eighty percent of anecdotes about people around them described harm'}


def check(ctx):
    q = ctx.find('anthropic2', r'Most people \(76%\) who spoke about economic change in their own lives')
    if q and ctx.find('anthropic2', r'over 80% of those anecdotes were about AI making someone worse off'):
        return ctx.fail('anthropic2', q, 'The contrast is reported, but the first denominator is broader than personal finances.')
    return ctx.need('anthropic2', q, 'Check both populations and percentages.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
