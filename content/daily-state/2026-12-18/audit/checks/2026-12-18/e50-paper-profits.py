import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-paper-profits', 'artifact': 'episode', 'type': 'number', 'story': 'Benchmark audit', 'quote': "generating quindecillion-dollar paper profits that forced the benchmark's retirement"}


def check(ctx):
    q = ctx.find('luminabench', r'Astra made \$1\.4 quindecillion')
    return ctx.need('luminabench', q, 'The account alleges an amount and separately alleges retirement; it does not identify the figure as net profit or establish that the amount itself triggered retirement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
