import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-brockman-title', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'OpenAI President Greg Brockman'}


def check(ctx):
    return ctx.require('gdb', r'AFFILIATION NOTE \(scan\): OpenAI co-founder and President')


if __name__ == '__main__':
    run_cli(CLAIM, check)
