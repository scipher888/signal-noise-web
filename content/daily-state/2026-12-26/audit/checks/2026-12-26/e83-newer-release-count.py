import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-newer-release-count', 'artifact': 'episode', 'type': 'comparison', 'story': 'Multi-agent drift', 'quote': 'Newer July-to-October releases dropped to fifteen of seven thousand seven hundred twenty-eight runs'}


def check(ctx):
    return ctx.require('multi', r'46 models in the study released from July through October 2026, only 15 of 7,728 conversations were graded as relishing harm')


if __name__ == '__main__':
    run_cli(CLAIM, check)
