import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-ecg-edge', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind medical preprint', 'quote': 'Opus five point five edged Neon on electrocardiograms'}


def check(ctx):
    return ctx.require('gemini4', r'Claude Opus 5\.5 edges Neon on rendered 12-lead ECGs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
