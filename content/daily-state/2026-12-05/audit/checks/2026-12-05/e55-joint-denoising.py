import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-joint-denoising', 'artifact': 'episode', 'type': 'comparison', 'story': 'FLUNG 8B', 'quote': 'Instead of predicting one word at a time or initializing from an autoregressive model, FLUNG denoises blocks of one hundred twenty-eight tokens together'}


def check(ctx):
    return ctx.require('bfl', r'autoregressive models emit one token per forward pass', r'FLUNG 8B is pre-trained without autoregressive initialization', r'Text is generated semi-autoregressively in blocks of 128 tokens', r'Within a block, all positions are denoised jointly', note='The source compares tokens, not necessarily whole words, and describes generation, not every training stage.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
