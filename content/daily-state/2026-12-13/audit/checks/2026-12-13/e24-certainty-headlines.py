import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-certainty-headlines', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math manuscripts', 'quote': 'formal certainty lags behind the headlines'}


def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'This collection includes results at different stages of verification'), 'Assessing the gap requires comparing specific headlines with verification status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
