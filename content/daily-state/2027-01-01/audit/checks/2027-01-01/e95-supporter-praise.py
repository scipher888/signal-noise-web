import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-supporter-praise', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': "Supporters praised Elon Musk's compute transparency, hardware dogfooding, and refusal-free stance on AI research"}


def check(ctx):
    return ctx.require('spacexsi2', r'praised Musk for providing concrete parameter counts, looping architecture disclosures, and training timelines', r'highlighted the promise of SpaceX hardware dogfooding', r'commentators welcomed a fourth genuine frontier lab.*declining to restrict AI/RSI', note='Different commentators praised different aspects.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
