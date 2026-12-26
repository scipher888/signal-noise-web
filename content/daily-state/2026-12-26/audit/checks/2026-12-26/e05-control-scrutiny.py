import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-control-scrutiny', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR control report', 'quote': "fresh scrutiny of METR's Anthropic control report over review bottlenecks and log security"}


def check(ctx):
    return ctx.require('metr', r'METR at Anthropic: The Control Report.*Zvi Mowshowitz', r'Humans review only a tiny fraction', r'RID could erase key inference logs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
