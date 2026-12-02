import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-kimi-head-to-head', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Amazon Ergo', 'quote': 'trails Kimi K3.1 Pro on three of four public coding tests'}


def check(ctx):
    q = ctx.find('amazon', r'we tested it on four public coding benchmarks')
    return ctx.need('amazon', q, 'The number of public tests is supported, but the snapshot does not supply the Kimi-versus-Ergo rows.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
