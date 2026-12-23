import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-riemann-score', 'artifact': 'takeaways', 'type': 'number', 'story': 'Mistral Discovery', 'quote': 'seventy-three point three percent on RiemannBench v1.1'}


def check(ctx):
    return ctx.require('mistral', r'Riemann-bench v1\.1', r'20\.0%73\.3%38\.4%.*Mistral Large 4\(1T\)Mistral 5 Flash')


if __name__ == '__main__':
    run_cli(CLAIM, check)
