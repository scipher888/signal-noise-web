import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-five-person-workflow', 'artifact': 'episode', 'type': 'number', 'story': 'Shared Work', 'quote': 'a five-person workflow'}


def check(ctx):
    q = ctx.find('mollick', r'I.m one of five board members of a rice, wheat and soybean cooperative')
    return ctx.need('mollick', q, 'A five-member board is mentioned, but that does not establish the size of the workflow in this analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
