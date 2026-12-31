import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-alleged-distillation', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude access', 'quote': 'over alleged Grok distillation'}


def check(ctx):
    return ctx.require('spacex', r'The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok', r'Training one AI model on another’s answers is called distillation', r'Anthropic’s leaders complained to SpaceX', r'SpaceX then shut off access')


if __name__ == '__main__':
    run_cli(CLAIM, check)
