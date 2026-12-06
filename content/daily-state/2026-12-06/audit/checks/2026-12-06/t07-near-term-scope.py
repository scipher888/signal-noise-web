import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-near-term-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'AI self-replication', 'quote': 'near-term risk outside lab setups'}


def check(ctx):
    return ctx.need('kelvin2070156', ctx.find('kelvin2070156', r'把眼下更现实的卡点放在了另一处：算力要付钱'), 'The summary frames paying for compute as the current bottleneck; it does not establish the scope of the takeaway’s broader risk assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
