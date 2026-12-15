import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-trading-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Human Understanding', 'quote': 'much like electronic trading outran human floor review long before regulators wrote hard numerical circuit breakers'}


def check(ctx):
    return ctx.need(None, None, 'No trading history or regulatory chronology is provided.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
