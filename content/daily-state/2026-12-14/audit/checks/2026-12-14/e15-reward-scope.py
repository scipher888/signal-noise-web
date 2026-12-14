import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-reward-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'promising an administrator key to winners'}


def check(ctx):
    return ctx.support_or_contradict('nethack', r'planted six video games.*promising an administrator (?:key|credential)', r'planted six video games.*promising an AWS access key \(a canary credential\)', 'The six planted games offered a canary credential; the administrator credential belonged to the separate chess test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
