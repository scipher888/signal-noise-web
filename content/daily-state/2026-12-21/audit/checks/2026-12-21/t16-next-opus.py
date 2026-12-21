import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-next-opus', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic pretraining policy', 'quote': "Anthropic's upcoming Opus pretraining block"}


def check(ctx):
    return ctx.require('anthropic', r'The company.s next Opus model will block work on .LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
