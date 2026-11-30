import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-next-test', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent memory', 'quote': 'Keeping the foreground loop and the background truth aligned is the next test'}


def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'Does the task update along with the conversation'), 'Prioritizing the next test is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
