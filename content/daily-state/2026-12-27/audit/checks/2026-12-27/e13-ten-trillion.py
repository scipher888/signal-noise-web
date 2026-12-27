import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-ten-trillion', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia strategy', 'quote': 'Nvidia hits ten trillion dollars on recurring global revenue'}


def check(ctx):
    return ctx.require('mrmikeinvesting', r'\$NVDA will become a \$10T company', r'receive a recurring % of the global economy under high margin revenues', note='Supported only as the preceding attributed prediction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
