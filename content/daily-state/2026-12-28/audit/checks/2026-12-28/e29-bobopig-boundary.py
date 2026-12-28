import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-bobopig-boundary', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'Bobopig backing game binary protection while rejecting remote-unlocked host inventories in chat apps'}


def check(ctx):
    return ctx.require('bobopig57', r'I ship games and build anti-reverse-engineering tools', r'I am all for locking down your own binary', r'I draw the line at a chat app letting a remote server unlock a live inventory')


if __name__ == '__main__':
    run_cli(CLAIM, check)
