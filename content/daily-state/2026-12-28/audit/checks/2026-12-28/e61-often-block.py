import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-often-block', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'its filters often block number theory and complexity work'}


def check(ctx):
    return ctx.require('choblin29', r'Anthropic admitted its own cryptanalysis filters now .often block. number theory, complexity theory', note='This checks Choblin’s account, not the original Anthropic statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
