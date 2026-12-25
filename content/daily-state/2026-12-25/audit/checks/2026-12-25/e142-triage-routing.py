import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e142-triage-routing', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind medical preprint', 'quote': 'Leading ten of twelve benchmarks and cutting API cost matter for routing routine triage'}


def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'workload-aware routing fits better than one default model'), 'The benchmark and cost results do not measure routine triage outcomes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
