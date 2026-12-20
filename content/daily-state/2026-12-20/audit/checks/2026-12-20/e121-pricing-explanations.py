import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-pricing-explanations', 'artifact': 'episode', 'type': 'qualifier', 'story': 'API costs and quotas', 'quote': 'Whether rivals are subsidized or simply leaner'}


def check(ctx):
    return ctx.require('claude', r'possible the Claude competitors discussed here\s+are artificially cheapened through subsidies', r'Claude models use many, many more\s+tokens to complete the same work', note='Possible explanations, not established causes of rival pricing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
