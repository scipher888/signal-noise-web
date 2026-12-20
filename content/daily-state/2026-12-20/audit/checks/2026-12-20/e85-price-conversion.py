import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-price-conversion', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'nine point four cents input, three tenths of a cent cached, and thirty-seven point five cents output per million tokens'}


def check(ctx):
    return ctx.require('claude2', r'\$0\.0938 input / \$0\.375 output per million tokens', r'\$0\.003 vs \$0\.0938 per million tokens', note='USD figures convert to 9.38, 0.3 and 37.5 cents; 9.38 rounds to 9.4.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
