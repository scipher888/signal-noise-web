import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-researcher-overlap', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': "researchers also noted key definitions overlapped with David Bryant and Paul Tupper's 2012 work on diversity theory without initial citation"}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'OpenAI.s Euclidean geometry of tensors overlaps with David Bryant and Paul Tupper work on .Diversity Theory. without proper attribution'), 'Verify the specific definitions, initial citations, and researchers’ original statements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
