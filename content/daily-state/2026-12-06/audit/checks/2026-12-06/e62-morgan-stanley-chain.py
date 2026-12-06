import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-morgan-stanley-chain', 'artifact': 'episode', 'type': 'attribution', 'story': 'Chip export controls', 'quote': 'highlighting a post citing a Morgan Stanley report that Chinese chipmaker CXMT began mass producing HBM3e memory in November at forty percent yield'}


def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'whole heartedly agree with these key points that Alvin makes'), 'The linked post and Morgan Stanley report are not in the snapshot; verify the attribution chain, production date, and yield.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
