import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-unrestricted-weights', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude release', 'quote': 'Restricting paying researchers from studying pretraining while keeping unrestricted weights inside the lab'}


def check(ctx):
    q = ctx.find('anthropic2', r'Our own research models don.t have these limits')
    return ctx.need('anthropic2', q, 'The cited exemption is from the external pretraining limits; the source does not establish a blanket absence of internal restrictions or describe a particular copy of the weights.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
