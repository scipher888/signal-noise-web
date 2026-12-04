import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-truck-metrics-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'Across held-out truck crashes, Mistral reports fourteen percent lower error on Occupant Load Criterion, twenty-three percent lower on peak deceleration, and nineteen percent lower on velocity change compared with baseline physics networks.'}


def check(ctx):
    q = ctx.find('mistral', r'our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV')
    if not q or ctx.absent('mistral', r'Mean relative error over 873 held-out pickup truck crashes'):
        return ctx.need('mistral', q, 'Verify the benchmark results and population.')
    return ctx.fail('mistral', q, 'The figures are against the best same-size baseline, not baseline physics networks without a size qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
