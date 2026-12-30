import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-google-disclosure', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Google intrusion', 'quote': 'Google disclosed that a December 24 and 25 intrusion tied to an employee credential copied code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon in a standalone testing environment'}


def check(ctx):
    return ctx.require('deepmind', r'On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment', r'The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
