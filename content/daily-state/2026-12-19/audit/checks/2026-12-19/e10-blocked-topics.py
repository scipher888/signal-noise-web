import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-blocked-topics', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic pretraining restrictions', 'quote': 'covering data, tokenizers, architectures, optimizers, and scaling'}


def check(ctx):
    return ctx.require('anthropic', r'block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling')


if __name__ == '__main__':
    run_cli(CLAIM, check)
