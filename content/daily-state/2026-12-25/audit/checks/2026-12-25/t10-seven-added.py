import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-seven-added', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'after adding seven unnamed internal models'}


def check(ctx):
    return ctx.require('openai2', r'adding seven previously unpublished internal models to OECI', r'The seven added models were not named or described', note='The models were added to the updated index; this does not show that their addition caused capability growth.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
