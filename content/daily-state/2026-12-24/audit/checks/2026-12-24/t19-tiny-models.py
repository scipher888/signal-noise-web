import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-tiny-models', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI EIM-1 investigation', 'quote': 'tiny language models'}


def check(ctx):
    return ctx.require('openai22', r'language models.*were extremely small', r'language models ranging from approximately 130,000 to 1\.2 million trainable parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
