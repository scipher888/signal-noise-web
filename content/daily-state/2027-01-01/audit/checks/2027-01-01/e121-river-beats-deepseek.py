import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-river-beats-deepseek', 'artifact': 'episode', 'type': 'comparison', 'story': 'River one', 'quote': 'its base model beats thirty-three-trillion-token DeepSeek V four Pro Base on execution coding benchmarks at half the compute'}


def check(ctx):
    q = ctx.find('river', r'half the compute of 33T-token DeepSeek-V4-Pro-Base')
    if not q:
        return ctx.need('river', None, 'Verify baseline token count and approximate pretraining compute ratio.')
    return ctx.require('spacexsi2', r'River AI claims River-1-Base.*59\.9% vs\. 44\.4% for DeepSeek V4 Pro Base on River.s SWE-bench Verified test at roughly half the pretraining compute', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
