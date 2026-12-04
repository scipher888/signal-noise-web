import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-gemma-base', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'MedGemma 2, built on Gemma 4'}


def check(ctx):
    return ctx.require('medgemma', r'Built on Gemma 4, it adds native medical tool calling')


if __name__ == '__main__':
    run_cli(CLAIM, check)
