import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-weekend', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math manuscripts', 'quote': 'this weekend'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'OpenAI is DDoS-ing everyone with math proofs on a Saturday'), 'The comment dates a drop, not necessarily the release of the entire 748-manuscript catalogue.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
