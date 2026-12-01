import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-shared-rules-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Shared Work', 'quote': 'the hard work is writing the shared rules and contracts that let everything connect'}


def check(ctx):
    q = ctx.find('btaylor2', r'The interesting flip isn.t a new syntax\. It.s that the scarce skill becomes writing the contract, not the implementation')
    return ctx.need('btaylor2', q, 'This is a synthesis about where the difficulty lies, not an empirical finding across teams and code.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
