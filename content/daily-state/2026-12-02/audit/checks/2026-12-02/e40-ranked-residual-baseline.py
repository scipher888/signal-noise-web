import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-ranked-residual-baseline', 'artifact': 'episode', 'type': 'qualifier', 'story': 'CellGemma', 'quote': 'CellGemma only ranks the genes that shift up or down from a dataset average'}


def check(ctx):
    return ctx.require('deepmind', r'a dataset-wide mean-shift prediction, as a ranked gene list', r'Output:\s*A ranked list of residual differentially expressed genes relative to the mean-shift prediction \(\+GENE for upregulated, -GENE for downregulated\)', note='“Dataset average” here means the dataset-wide mean-shift prediction, not raw average expression.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
