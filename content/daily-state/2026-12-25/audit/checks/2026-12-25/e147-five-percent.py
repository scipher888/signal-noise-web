import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e147-five-percent', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'the last five percent of silent omissions'}


def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'fluent text can hide silent omissions and unsupported claims'), 'No 5% silent-omission metric is stated in that evidence; determine whether the number is rhetorical.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
