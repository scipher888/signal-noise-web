import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-erdil-verification-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'Technical bottlenecks', 'quote': 'as Erdil argued, math proofs are cheap to verify on a laptop, whereas checking whether an AI research idea scales costs massive compute and still misleads'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'The transcript is needed to verify Erdil’s attribution and the claims about verification cost and misleading results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
