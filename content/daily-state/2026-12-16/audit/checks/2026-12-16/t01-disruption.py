import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-disruption', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Moscow recruitment network', 'quote': 'Anthropic, OpenAI, and Meta disrupted a Moscow recruitment network'}


def check(ctx):
    return ctx.require('russia', r'Anthropic, OpenAI, and Meta each detected and disrupted activity on our respective services', r'managed by Skala Technologies LLC, a software services company registered in Moscow')


if __name__ == '__main__':
    run_cli(CLAIM, check)
