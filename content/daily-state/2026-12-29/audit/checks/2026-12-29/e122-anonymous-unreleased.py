import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-anonymous-unreleased', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia rumor', 'quote': 'Anonymous stories of seventy-two-hour breakthroughs on unreleased silicon'}


def check(ctx):
    q = ctx.find('kcapitalx', r'being trained on NVIDIA.s most advanced GPUs before other AI labs even get access')
    return ctx.fail('kcapitalx', q, 'Being ahead of other labs’ access does not establish unreleased silicon, and the origin of the claims is not established as anonymous.') if q else ctx.need('kcapitalx', None, 'Need evidence about provenance and hardware release status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
