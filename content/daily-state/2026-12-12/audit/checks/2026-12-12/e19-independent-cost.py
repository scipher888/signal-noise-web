import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-independent-cost', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra benchmarks', 'quote': 'Independent benchmarking from Artificial Analysis confirms that cost advantage'}


def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2', note='Supports the measured cost advantage on this index, not replication of OpenAI’s Terminal-Bench result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
