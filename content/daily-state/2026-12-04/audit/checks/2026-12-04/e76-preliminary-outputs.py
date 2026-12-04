import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-preliminary-outputs', 'artifact': 'episode', 'type': 'attribution', 'story': 'MedGemma 2', 'quote': 'Google stresses that outputs remain preliminary and require clinical validation'}


def check(ctx):
    return ctx.require('medgemma', r'All model outputs should be considered preliminary and require independent verification, clinical correlation', r'not intended to be used without appropriate validation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
