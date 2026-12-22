import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-hardware-cost', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'OpenAI says SemiAnalysis-validated kernels for Kimi K3.1-Pro could cut a one-hundred-million-dollar hardware bill to twenty-eight million'}


def check(ctx):
    return ctx.require('openai', r'applied our workflow to Moonshot AI.s Kimi K3\.1-Pro', r'Our benchmarks, validated by SemiAnalysis, suggest GPT-Ada.s software could cut a \$100 million hardware bill to as little as \$28 million for the same traffic, depending on the target generation speed', note='Validation applies to the benchmarks; the cost reduction is a conditional projection.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
