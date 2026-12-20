import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-analysis-date', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'a December 15th analysis'}


def check(ctx):
    return ctx.require('claude', r'blog 2026-12-15')


if __name__ == '__main__':
    run_cli(CLAIM, check)
