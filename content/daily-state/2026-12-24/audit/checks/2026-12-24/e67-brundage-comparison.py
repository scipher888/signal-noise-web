import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-brundage-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR audit', 'quote': 'Miles Brundage noted OpenAI appears far less AI-run internally than Anthropic'}


def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage: This data seems to suggest that OpenAI is nowhere near as AI-run as Anthropic is currently')


if __name__ == '__main__':
    run_cli(CLAIM, check)
