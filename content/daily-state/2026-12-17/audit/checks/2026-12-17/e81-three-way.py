import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-three-way', 'artifact': 'episode', 'type': 'comparison', 'story': 'Requesty benchmark', 'quote': 'ties Claude Sonnet 5.5 and GPT-6 Astra for fourth among thirty-six models'}


def check(ctx):
    return ctx.require('deepseek', r'That ties it for 4th place out of 36 models with Claude Sonnet 5\.5 and GPT-6 Astra')


if __name__ == '__main__':
    run_cli(CLAIM, check)
