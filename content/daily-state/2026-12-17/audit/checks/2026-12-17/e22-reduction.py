import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-reduction', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Titanium', 'quote': "over seven times lower than Gemini 4 Neon's two point three percent"}


def check(ctx):
    return ctx.require('gemini', r'0\.3% attack success rate at 15 attempts', r'more than a 7x reduction.*2\.3% for Neon', note='Comparison concerns ASR@15.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
