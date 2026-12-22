import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-naam-november', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Constitution', 'quote': "Naam resurfaced his November analysis of Kirgis and Hua's earlier 2026 study"}


def check(ctx):
    q = ctx.find('ramez22', r'in experiments where Claude can edit its own Constitution')
    return ctx.need('ramez22', q, 'The post revisits the experiment, but the shortened URLs do not establish that it links back to his November article.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
