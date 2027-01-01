import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e159-production-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok five', 'quote': 'request-only betas and leaderboards where rivals refused specific prompts always look brighter in launch charts than in messy production debugging'}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'I bet much further behind in real world usage'), 'A prediction is not evidence for an always-true comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
