import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-receipts-and-rescoring', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Writer study', 'quote': 'receipts are public and cross-checked with an NVIDIA model'}


def check(ctx):
    q = ctx.find('claude', r're-classified them independently using nvidia/nemotron-3-ultra-550b-a55b \(35 valid parses\)')
    if q:
        return ctx.fail('claude', q, 'NVIDIA reclassified a stratified sample of cases; it did not verify the public serving receipts.')
    return ctx.need('claude', None, 'Verify what NVIDIA cross-checked and which receipts are public.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
