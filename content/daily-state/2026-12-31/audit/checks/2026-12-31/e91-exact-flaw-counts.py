import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-exact-flaw-counts', 'artifact': 'episode', 'type': 'number', 'story': 'Ramp audit', 'quote': 'thirty-four flaws for DeepSeek versus ten for OpenAI and eight for Anthropic'}


def check(ctx):
    return ctx.require('polymarketmoney', r'DeepSeek finds 34 security flaws in a \$1,000 test, compared with 10 for OpenAI and 8 for Anthropic', note='Matches the X post, not a count established by the supplied Ramp article.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
