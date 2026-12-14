import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-thread-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tracebit game traps', 'quote': "@choblin29's viral X thread highlighted Claude Opus 5 checking a secret door over twelve thousand times"}


def check(ctx):
    q = ctx.find('choblin29', r'@choblin29:.*Dario Amodei just revealed on 60 Minutes')
    return ctx.fail('choblin29', q, 'The cited post is about Amodei’s biology remarks, not the alleged game anecdote.') if q and ctx.absent('choblin29', r'Claude Opus 5.*secret door.*(?:over|more than) 12,?000') else ctx.need('choblin29', q, 'Verify the thread, count and virality.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
