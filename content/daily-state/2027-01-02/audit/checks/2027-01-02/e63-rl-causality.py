import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-rl-causality', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': "coding via verifiable reinforcement learning unlocked Anthropic's surge"}


def check(ctx):
    q = ctx.find('simonw', r'This revenue growth appears to be almost entirely driven by Claude Code')
    return ctx.fail('simonw', q, 'A tentative attribution to Claude Code is not a direct causal finding about the training method.') if q else ctx.need('simonw', q, 'Check the causal language.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
