import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-skeptic-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Skeptics, including Strogatz himself and Fields medallists cited in the report, note that the Riemann and abc claims remain unreviewed by peers, some proofs remain unpublished statements'}


def check(ctx):
    return ctx.require('framing', r'Strogatz.*Fields medallists.*Riemann.*abc.*peer review', r'proofs remain unpublished')


if __name__ == '__main__':
    run_cli(CLAIM, check)
