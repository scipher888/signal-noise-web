import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-early-reactions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Qwen Audio', 'quote': 'Early reactions immediately probed the sync gap'}


def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'Does the task update along with the conversation'), 'The reply raises the issue, but its elapsed time after launch is not shown.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
