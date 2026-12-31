import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-immediate-pushback', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': "Critics pushed back immediately on Amodei's policy pitch"}


def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'read the very last sentence of his post'), 'The snapshot establishes a response by one critic, not multiple critics or the delay after Amodei’s post.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
