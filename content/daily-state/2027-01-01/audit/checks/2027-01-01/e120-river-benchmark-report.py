import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-river-benchmark-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'River AI reports its base model beats thirty-three-trillion-token DeepSeek V four Pro Base on execution coding benchmarks at half the compute'}


def check(ctx):
    q = ctx.find('spacexsi2', r'River AI claims River-1-Base.*59\.9% vs\. 44\.4% for DeepSeek V4 Pro Base.*roughly half the pretraining compute')
    if not q:
        return ctx.need('spacexsi2', None, 'Verify the reported execution benchmark comparison.')
    return ctx.require('river', r'half the compute of 33T-token DeepSeek-V4-Pro-Base', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
