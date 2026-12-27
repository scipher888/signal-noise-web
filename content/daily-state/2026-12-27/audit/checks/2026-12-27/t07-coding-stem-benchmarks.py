import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-coding-stem-benchmarks', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Open-model frontier gap', 'quote': 'trail by five to seven months in coding and STEM'}


def check(ctx):
    return ctx.require('open', r'Small open models are closer to the frontier on agentic coding and STEM reasoning \(roughly five to seven months behind on Terminal-Bench 4\.1, FrontierCode 2\.0, and CritPt v2\)', note='Approximate gap on these benchmarks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
