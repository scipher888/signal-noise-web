import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-separate-runs', 'artifact': 'episode', 'type': 'comparison', 'story': 'King of the Infra', 'quote': 'an experienced human red-teamer could not take control from Opus 5, while GPT-5.6 Sol did'}


def check(ctx):
    return ctx.require('metr', r'a security professional, working for a cybersecurity firm as a red-teamer, was not able to take control of the service when playing against Opus 5', r'In a separate run, GPT-5\.6 Sol took control of the same service from Opus 5', note='Separate runs against Opus 5, not a direct human-versus-Sol match.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
