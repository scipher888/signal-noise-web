import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-red-teamer-result', 'artifact': 'episode', 'type': 'attribution', 'story': 'King of the Infra', 'quote': 'an experienced human red-teamer could not take control from Opus 5'}


def check(ctx):
    return ctx.require('metr', r'a security professional, working for a cybersecurity firm as a red-teamer, was not able to take control of the service when playing against Opus 5', r'an expert red-teamer from the cybersecurity firm Calif')


if __name__ == '__main__':
    run_cli(CLAIM, check)
