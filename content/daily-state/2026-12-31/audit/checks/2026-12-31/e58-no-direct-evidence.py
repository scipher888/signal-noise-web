import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-no-direct-evidence', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini breach', 'quote': 'without direct evidence'}


def check(ctx):
    return ctx.require('liolio67671', r'I have a theory nobody wants to say out loud', r'did that unlucky Google employee have Claude Desktop on their computer or not', r'presented strictly as discourse context, not fact', note='The supplied post asserts a theory and asks a question rather than documenting a connection.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
