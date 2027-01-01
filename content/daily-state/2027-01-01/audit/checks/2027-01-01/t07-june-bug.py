import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-june-bug', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Git diff uploads', 'quote': 'a June bug'}


def check(ctx):
    return ctx.require('chatgpt2', r'Tibo acknowledged that a bug introduced in June allowed Git diff analytics to bypass the analytics setting')


if __name__ == '__main__':
    run_cli(CLAIM, check)
