import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-fan-praise', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer reactions', 'quote': "fans praised Astra's speed and cost"}


def check(ctx):
    return ctx.require('kimmonismus', r'I love it!', r'API 25% faster, price unchanged', r'Better than 6\.2 much cheaper and more rates', note='Supports an example of favorable commentary, not the prevalence of that reaction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
