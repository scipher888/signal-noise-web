import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e134-opposite-trap', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'Garman and Liu Shengyu pinpoint the opposite trap'}


def check(ctx):
    q = ctx.find('snowden', r'He also called it dangerous to trust only a handful of private companies with the technology')
    if q and ctx.find('snowden2', r'a technological monopoly held by closed-source AI companies could usher in a dystopian society'):
        return ctx.ok('snowden', q, 'Both warn about concentrating control; Gao reports Liu’s separate warning.')
    return ctx.need('snowden', q, 'Need the concentration-of-power concern attributed to both people.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
