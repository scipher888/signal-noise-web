import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-pretraining-policy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': 'Anthropic blocking future Opus models from language model pretraining research'}


def check(ctx):
    return ctx.require('mitnc', r'starting with its next Opus model it will block public users from conducting LLM pretraining research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
