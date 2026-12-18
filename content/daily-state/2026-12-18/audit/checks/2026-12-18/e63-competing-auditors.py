import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-competing-auditors', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'competing evaluation vendors also publish audits'}


def check(ctx):
    return ctx.require('gpt63', r'Many public benchmark audits also come from companies that sell competing benchmarks or training environments')


if __name__ == '__main__':
    run_cli(CLAIM, check)
