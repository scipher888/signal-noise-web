import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-guesses-not-only-factor', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra hallucinations', 'quote': 'it simply guesses confidently instead of abstaining'}


def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra knows slightly less than GPT-6\.2 Astra but abstains less often, so more of its answers are confident guesses')
    return ctx.fail('gpt2', q, 'Less abstention is supported, but “simply” omits the reported knowledge difference.') if q else ctx.need('gpt2', None, 'Verify the explanation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
