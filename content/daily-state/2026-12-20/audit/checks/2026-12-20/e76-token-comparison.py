import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-token-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'API costs and quotas', 'quote': 'Claude Fable 5.2 uses far more tokens per task than GPT-6.3 Astra'}


def check(ctx):
    return ctx.require('claude', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×.*\s+the price of GPT-6\.3 Astra', r'\$40/M\s+input, \$8/M output for Fable and Astra', r'Differences in tokens-per-task\s+drive the cost-per-task numbers above', r'Claude models use many, many more\s+tokens to complete the same work', note='Checks Schwab’s benchmark comparison, not a general workload guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
