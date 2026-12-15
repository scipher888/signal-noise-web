import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-essay-authors', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'Kai Chen and OpenAI published Preserving human understanding in the age of superintelligence'}


def check(ctx):
    return ctx.require('openai22', r'Preserving human understanding in the age of superintelligence', r'By Kai Chen \(Head of Alignment\) and OpenAI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
