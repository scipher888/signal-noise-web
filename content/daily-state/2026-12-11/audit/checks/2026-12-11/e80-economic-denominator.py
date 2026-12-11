import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-economic-denominator', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic public survey', 'quote': 'Seventy-six percent describing personal finances said AI helped them'}


def check(ctx):
    q = ctx.find('anthropic2', r'Most people \(76%\) who spoke about economic change in their own lives said that AI had improved their economic circumstances')
    if q:
        return ctx.fail('anthropic2', q, 'The denominator is people discussing economic change in their lives, not a subgroup discussing personal finances.')
    return ctx.need('anthropic2', None, 'Check the denominator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
