import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-price-splits', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI household spending', 'quote': 'banking data showing sharp price splits in consumer AI'}


def check(ctx):
    return ctx.require('a16z', r'courtesy of .*data from the PNC Economics team', r'Mean monthly spending per paying household is much higher.more than double.for Grok and Claude than it is for ChatGPT and Gemini')


if __name__ == '__main__':
    run_cli(CLAIM, check)
