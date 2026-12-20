import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-campaign-citations', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': "citing PyTorch and JAX, court filings alleging over seven million pirated books, June's unannounced answer weakening, and founder wealth estimates"}


def check(ctx):
    return ctx.require('mitnc2', r'PyTorch and JAX helped build Claude', r'Anthropic downloaded over seven million pirated copies', r'Publishers’ complaint', r'Anthropic weakened some answers without telling users', r'June rollout', r'Forbes estimated the seven founders’ combined wealth', note='Checks the campaign’s citations and allegations, not their independent truth.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
