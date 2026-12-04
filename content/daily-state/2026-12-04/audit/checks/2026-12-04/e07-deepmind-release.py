import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-deepmind-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'MedGemma 2', 'quote': 'Google DeepMind released MedGemma 2'}


def check(ctx):
    return ctx.require('googledeepmind', r'Official Google DeepMind account; company-reported release', r'@GoogleDeepMind: MedGemma 2 is our')


if __name__ == '__main__':
    run_cli(CLAIM, check)
