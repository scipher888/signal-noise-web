import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-anthropic-next-opus', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Anthropic announced it will block large language model pretraining research starting with its next Opus model'}


def check(ctx):
    return ctx.require('anthropic', r'expanding safeguards on the use of Claude for AI research', r'Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
