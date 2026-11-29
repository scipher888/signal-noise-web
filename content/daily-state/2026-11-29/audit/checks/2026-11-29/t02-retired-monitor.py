import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-retired-monitor', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Monitor study', 'quote': 'retired GPT-5.4 monitor'}


def check(ctx):
    return ctx.require('uk2', r'ex-production \(no longer in-use\) monitor from OpenAI', r'It runs GPT-5\.4 with a retired monitoring prompt')


if __name__ == '__main__':
    run_cli(CLAIM, check)
