import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-private-inference', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'OpenAI pitches encrypted Private Inference'}


def check(ctx):
    return ctx.require('choblin29', r'OpenAI is already moving in to poach them with encrypted Private Inference', note='Attribution is to Choblin’s account, not an independently fetched OpenAI announcement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
