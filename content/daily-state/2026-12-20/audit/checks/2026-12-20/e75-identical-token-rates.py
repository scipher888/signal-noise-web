import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-identical-token-rates', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'identical rates of forty dollars input and eight dollars output per million tokens'}


def check(ctx):
    return ctx.require('claude', r'charge the same prices per token right\s+now \(\$40/M\s+input, \$8/M output for Fable and Astra\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
