import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-neon-score', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': "Gemini 4 Neon's two point three percent"}


def check(ctx):
    return ctx.require('gemini', r'more than a 7x reduction.*2\.3% for Neon', r'Gemini 4 Neon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
