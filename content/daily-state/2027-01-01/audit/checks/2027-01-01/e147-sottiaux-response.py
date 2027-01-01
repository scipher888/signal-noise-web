import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e147-sottiaux-response', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'Thibault Sottiaux moved fast to kill the upload path and purge stored diffs'}


def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs.*@thsottiaux', r'@thsottiaux.*server-side fix', note='Reports OpenAI’s actions via Sottiaux; establishes initiation, not completion of deletion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
