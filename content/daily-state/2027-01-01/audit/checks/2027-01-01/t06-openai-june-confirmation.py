import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-openai-june-confirmation', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Git diff uploads', 'quote': 'OpenAI confirmed as a June bug'}


def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI.s @thsottiaux confirmed a real bug introduced in June')


if __name__ == '__main__':
    run_cli(CLAIM, check)
