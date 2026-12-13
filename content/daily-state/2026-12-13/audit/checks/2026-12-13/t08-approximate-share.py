import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-approximate-share', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI math manuscripts', 'quote': 'only about 42 percent'}


def check(ctx):
    return ctx.require('openai2', r'The repository has ~42% top-line results formalized')


if __name__ == '__main__':
    run_cli(CLAIM, check)
