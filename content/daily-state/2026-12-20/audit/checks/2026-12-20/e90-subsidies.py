import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-subsidies', 'artifact': 'episode', 'type': 'qualifier', 'story': 'API costs and quotas', 'quote': 'rival pricing may be subsidized'}


def check(ctx):
    return ctx.require('claude', r'possible the Claude competitors discussed here\s+are artificially cheapened through subsidies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
