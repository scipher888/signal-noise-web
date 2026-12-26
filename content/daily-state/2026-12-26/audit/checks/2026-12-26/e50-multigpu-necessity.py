import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-multigpu-necessity', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ling-3.3-flash', 'quote': 'deployment still demands multi-GPU nodes'}


def check(ctx):
    q = ctx.find('ling', r'Recommended recipe with 1M context.*4-GPU Blackwell nodes')
    return ctx.fail('ling', q, 'A recommended multi-GPU recipe does not establish a universal deployment requirement.') if q else ctx.need('ling', None, 'Check minimum hardware requirements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
