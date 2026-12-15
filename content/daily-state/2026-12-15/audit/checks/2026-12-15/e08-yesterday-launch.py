import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-yesterday-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'OpenAI launched Skydive yesterday in the ChatGPT macOS app'}


def check(ctx):
    return ctx.require('openai', r'December 14, 2026', r'rolling out Skydive today in the ChatGPT desktop app (?:for|on) macOS', note='Yesterday relative to the stated December 15 edition date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
