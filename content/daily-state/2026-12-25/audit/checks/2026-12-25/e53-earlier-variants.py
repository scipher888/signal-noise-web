import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-earlier-variants', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'on earlier Argon and Carbon variants'}


def check(ctx):
    return ctx.require('gemini4', r'on earlier Gemini 4 Argon \(now deprecated\) and Gemini 4 Carbon model variants')


if __name__ == '__main__':
    run_cli(CLAIM, check)
