import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-wallet-share', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI household spending', 'quote': 'raw spend numbers versus wallet share'}


def check(ctx):
    return ctx.need('a16z', ctx.find('a16z', r'mostly splitting the same ~\$30 across vendors'), 'The fragment gives no specific comparison; wallet splitting is posed as a question.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
