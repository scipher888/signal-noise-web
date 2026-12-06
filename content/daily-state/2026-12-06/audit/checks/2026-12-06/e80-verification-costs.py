import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-verification-costs', 'artifact': 'episode', 'type': 'comparison', 'story': 'Technical bottlenecks', 'quote': 'math proofs are cheap to verify on a laptop, whereas checking whether an AI research idea scales costs massive compute and still misleads'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'The scan does not state this comparison or the scope of either verification claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
