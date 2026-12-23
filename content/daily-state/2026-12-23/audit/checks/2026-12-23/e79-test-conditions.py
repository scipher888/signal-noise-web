import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-test-conditions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind oversight agent', 'quote': 'in Gray Swan AI testing on Gemini three point eight Flash alongside existing safeguards'}


def check(ctx):
    return ctx.require('deepmind', r'alongside existing safeguards in Gray Swan AI testing on Gemini 3\.8 Flash')


if __name__ == '__main__':
    run_cli(CLAIM, check)
