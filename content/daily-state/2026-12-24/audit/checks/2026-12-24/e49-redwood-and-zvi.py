import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-redwood-and-zvi', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': "On Redwood Research's blog and X, Buck Shlegeris and Zvi Mowshowitz focused on Anthropic's internal structure"}


def check(ctx):
    q = ctx.find('thezvi', r'once Anthropic fixes these particular stupid mistakes')
    return ctx.need('thezvi', q, 'The X post criticizes oversight, but does not clearly discuss organizational structure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
