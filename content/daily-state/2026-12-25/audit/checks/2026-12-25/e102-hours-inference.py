import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-hours-inference', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'recent math results took an internal model just hours'}


def check(ctx):
    return ctx.require('deredleritt3r', r'I am now nearly certain that arithmetic tensor geometry and Schanuel.s conjecture results were each the product of just a few hours of thinking by OpenAI.s latest internal model', note='Only the attributed inference is supported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
