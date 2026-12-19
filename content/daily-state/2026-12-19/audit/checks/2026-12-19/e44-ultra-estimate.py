import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-ultra-estimate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Helium', 'quote': "SemiAnalysis estimates Google's two-hundred-dollar Ultra plan offers usage limits worth seventy-two billion Helium tokens monthly"}


def check(ctx):
    return ctx.require('semianalysis_', r'@SemiAnalysis_: Google AI Ultra.s usage limit.*Gemini Helium.*\$200 price', r'Helium is far cheaper per token, so the same \$200 buys about 72 billion tokens a month')


if __name__ == '__main__':
    run_cli(CLAIM, check)
