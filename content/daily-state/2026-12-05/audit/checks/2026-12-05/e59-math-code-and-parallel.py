import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-math-code-and-parallel', 'artifact': 'episode', 'type': 'comparison', 'story': 'FLUNG 8B', 'quote': 'it matches open discrete diffusion models on math and code while holding up better during parallel generation'}


def check(ctx):
    return ctx.require('bfl', r'FLUNG 8B matches or exceeds prior baselines across math, code, and instruction following', r'Compared to the concurrent Sigma 8B\d*, our model tolerates more aggressive parallel decoding', r'Trained under identical conditions at 1B, the flow model gives up much less quality than masked or uniform-noise discrete diffusion', note='The matched comparison with discrete diffusion is at 1B; the cited 8B parallel comparison is with Sigma. Math results are not uniformly at parity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
