import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-provider-proof-file', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': 'Implementations generate an accompanying proof file verifying conformance'}


def check(ctx):
    return ctx.require('btaylor', r'each provider provides evidence of their conformance in the form of a proof alongside the implementation source code', r'To generate the proof, we run this command in the provider directory, which emits the package\.proof file')


if __name__ == '__main__':
    run_cli(CLAIM, check)
