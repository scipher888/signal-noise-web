import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-ex-production', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': 'a retired monitoring system that OpenAI previously ran in production'}


def check(ctx):
    return ctx.require('uk2', r'ex-production \(no longer in-use\) monitor from OpenAI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
