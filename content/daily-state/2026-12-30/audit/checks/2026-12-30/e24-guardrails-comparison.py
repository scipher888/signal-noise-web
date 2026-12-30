import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-guardrails-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind intrusion', 'quote': 'strict closed-lab guardrails handicap legitimate defenders while bad actors ignore restrictions'}


def check(ctx):
    return ctx.require('hesamation', r'ordinary developers and organizations need permission to access such capabilities from OpenAI and Anthropic', r'bad actors don.t give a damn about your safegaurds and regulations', r'you.re only as capable as you allow the defenders to be', note='Supports the attributed argument, not an independently established effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
