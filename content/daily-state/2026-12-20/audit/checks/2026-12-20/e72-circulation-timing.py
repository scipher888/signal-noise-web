import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-circulation-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'API costs and quotas', 'quote': "Circulating alongside today's debate"}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'blog 2026-12-15'), 'Publication date does not establish when the analysis circulated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
