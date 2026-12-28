import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-choblin-anthropic', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': "Choblin noting Anthropic's recent admission that its filters often block number theory and complexity work"}


def check(ctx):
    return ctx.require('choblin29', r'Six days ago, Anthropic admitted its own cryptanalysis filters now .often block. number theory, complexity theory')


if __name__ == '__main__':
    run_cli(CLAIM, check)
