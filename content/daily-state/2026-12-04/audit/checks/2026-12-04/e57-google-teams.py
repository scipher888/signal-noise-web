import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-google-teams', 'artifact': 'episode', 'type': 'attribution', 'story': 'MedGemma 2', 'quote': 'Google DeepMind and Google Research tackled the parallel problem in medicine with MedGemma 2'}


def check(ctx):
    return ctx.require('medgemma', r'contributed to this work, including.*Google DeepMind, and Google Research teams', r'MedGemma 2 brings native tool calling to this problem')


if __name__ == '__main__':
    run_cli(CLAIM, check)
