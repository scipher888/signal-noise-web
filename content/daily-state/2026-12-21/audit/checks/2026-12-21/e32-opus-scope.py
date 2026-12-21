import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-opus-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'Anthropic blocking future Opus models from language model pretraining research'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'Anthropic.*all future Opus models.*block.*LLM pretraining', r'The company.s next Opus model will block work on .LLM pretraining data', 'The specific block is announced for the next Opus; broader future releases are described as having capability limits.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
