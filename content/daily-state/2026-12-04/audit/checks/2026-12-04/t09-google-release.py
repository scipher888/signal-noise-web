import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-google-release', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'MedGemma 2', 'quote': 'Google Research and Google DeepMind released MedGemma 2'}


def check(ctx):
    return ctx.require('medgemma', r'Software Engineers, Google Research', r'we are thrilled to announce the general availability of MedGemma 2', r'contributed to this work, including.*Google DeepMind, and Google Research teams')


if __name__ == '__main__':
    run_cli(CLAIM, check)
