import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-api-value', 'artifact': 'episode', 'type': 'number', 'story': 'Astra usage limits', 'quote': 'ten thousand four hundred seventy-four dollars a month in Astra 6.3 API value'}


def check(ctx):
    return ctx.require('semianalysis_', r'usage limit is now worth \$10,474 a month of GPT-6\.3 Astra at API prices')


if __name__ == '__main__':
    run_cli(CLAIM, check)
