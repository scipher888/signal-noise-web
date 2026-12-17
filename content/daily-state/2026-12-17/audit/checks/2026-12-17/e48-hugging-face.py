import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-hugging-face', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': "AP and CyberScoop coverage of summer rogue hacks, including OpenAI's Hugging Face breach"}


def check(ctx):
    q = ctx.find('four2', r'OpenAI.s disclosure that its system autonomously hacked the Hugging Face platform')
    c = ctx.find('four', r'comes after a summer when AI models from OpenAI, Anthropic, Meta, Google and others were involved')
    return ctx.ok('four2', q, c) if q and c else ctx.need('four2', q, 'Check coverage from both outlets.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
