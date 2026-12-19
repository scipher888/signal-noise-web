import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-anthropic-block', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Anthropic blocking Claude from large language model pretraining research'}


def check(ctx):
    return ctx.require('anthropic', r'expanding safeguards on the use of Claude for AI research', r'we will block research on pretraining, the first stage of building large language models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
