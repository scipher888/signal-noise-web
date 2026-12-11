import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-access-and-jobs', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic public survey', 'quote': 'Africa and Latin America asked first for affordable access and worried most about jobs'}


def check(ctx):
    q = ctx.find('anthropic2', r'Better access was the top request in Africa and Latin America')
    if q:
        return ctx.fail('anthropic2', q, 'The top request was better access, not specifically affordable access. Work was reported separately as the most common area to protect.')
    return ctx.need('anthropic2', None, 'Check how the report categorizes access and work.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
