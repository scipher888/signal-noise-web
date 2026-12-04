import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-specialist-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'one shared model beats eight single-vehicle specialists trained with the same compute by two point seven percent on displacement and four point eight percent on plastic strain'}


def check(ctx):
    return ctx.require('mistral', r'eight specialist models, one per vehicle, trained with the same total compute', r'a single Crashtral model trained on all eight vehicles is more accurate than the specialists, by 2\.7% for displacement and 4\.8% for plastic strain')


if __name__ == '__main__':
    run_cli(CLAIM, check)
