import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-rumor-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Riemann eight K and Qwen', 'quote': 'claiming an Anthropic leak exposed a Riemann Hypothesis proof that made Qwen infinitely good at math and unlocked Riemann zeros just as Gemini restricted math'}


def check(ctx):
    return ctx.require('pshs04', r'google neon got nerfed.*from anthropic posted in a public server lean proof lines.*found the riemann hypothesis proof.*trained qwen on it.*qwen got infinitely good at math.*riemann zeros', note='Checks the rumor as attributed, not its truth.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
