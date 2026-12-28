import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-allowed-uses', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'DeepMind emphasized that defensive post-quantum migration, textbook study, and formal proof checking like verifying Signal remain allowed'}


def check(ctx):
    return ctx.require('gemini', r'defenders.*can still use Gemini to port their code to post-quantum cryptography', r'continues to support educational and textbook study', r'checking mathematical proofs, such as our work formally verifying the Signal protocol')


if __name__ == '__main__':
    run_cli(CLAIM, check)
