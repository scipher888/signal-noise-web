import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-no-immediate-threat', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Post-quantum migration', 'quote': 'no immediate widespread threat'}


def check(ctx):
    return ctx.support_or_contradict('pqc', r'do not present an immediate and widespread threat to that cryptography', r'recent SI advances (?:do present|present) an immediate and widespread threat', 'An assessment scoped to the cryptography in question, not an assertion of no threat at all.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
