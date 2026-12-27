import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-epoch-study-scope', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Open-model frontier gap', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent quantitative benchmarking study by Epoch AI')
    if not ctx.art_has(r'(?s)\bEpoch AI\b.{0,300}\b(?:Epoch Capabilities Index|ECI|benchmark(?:s|ing| study)?|measured on)\b'):
        return ctx.fail('framing', q, 'Identify the reported gap as a result of Epoch AI’s benchmarking.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
