import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-signatory-list', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'X commentators citing over seventeen hundred signatories including Yann LeCun, Andrew Ng, Andreessen Horowitz, Hugging Face, Unsloth, and Nvidia executives'}


def check(ctx):
    return ctx.require('ns123abc', r'Yann LeCun, Andrew Ng, a16z, Hugging Face, Unsloth,.*NVIDIA VPs.*1,719.*TRACE Act', note='Verifies what the X post cites, not institutional endorsement or the independently verified roster.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
