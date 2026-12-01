import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-upfront-token-tradeoff', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Truss', 'quote': 'trading extra upfront tokens for formal contracts and proof files'}


def check(ctx):
    return ctx.require('btaylor', r'A contract specifies data structures and functions along with their formally verified behaviors', r'when you publish a package, you spend as many tokens generating proofs as you do writing the code', r'To generate the proof, we run this command in the provider directory, which emits the package\.proof file')


if __name__ == '__main__':
    run_cli(CLAIM, check)
