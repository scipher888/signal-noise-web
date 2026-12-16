import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-credit', 'artifact': 'episode', 'type': 'opinion', 'story': 'Moscow recruitment', 'quote': 'Anthropic, OpenAI, and Meta deserve real credit for tracking the network down together'}


def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'each detected and disrupted activity on our respective services'), 'Deserving credit is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
