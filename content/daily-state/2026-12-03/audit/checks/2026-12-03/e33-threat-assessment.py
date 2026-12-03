import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-threat-assessment', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Federal statement', 'quote': 'no immediate and widespread threat'}


def check(ctx):
    return ctx.support_or_contradict('pqc', r'do not present an immediate and widespread threat to that cryptography', r'recent SI advances (?:do present|present) an immediate and widespread threat', 'The assessment is about the cryptography discussed, not a general guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
