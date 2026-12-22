import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-passing-designs', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI Voyager', 'quote': 'on passing RISC-V core designs'}


def check(ctx):
    return ctx.require('openai', r'64-bit RISC[-‑]V CPU core', r'We averaged estimated throughput across passing designs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
