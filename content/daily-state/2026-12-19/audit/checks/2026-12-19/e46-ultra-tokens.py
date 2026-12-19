import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-ultra-tokens', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Helium', 'quote': 'usage limits worth seventy-two billion Helium tokens monthly'}


def check(ctx):
    return ctx.require('semianalysis_', r'Helium is far cheaper per token, so the same \$200 buys about 72 billion tokens a month', note='Approximate API-equivalent estimate, not a literal token allotment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
