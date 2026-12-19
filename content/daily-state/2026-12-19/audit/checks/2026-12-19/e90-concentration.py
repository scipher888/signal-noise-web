import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-concentration', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic pretraining restrictions', 'quote': 'it mainly concentrates frontier experimentation inside a smaller club and pushes developers straight toward competitors'}


def check(ctx):
    return ctx.need('teknium', ctx.find('teknium', r'I officially use @OpenAI.s astra 6\.3'), 'An individual switch does not establish an industry-wide causal effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
