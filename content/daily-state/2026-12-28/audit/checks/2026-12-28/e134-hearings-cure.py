import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e134-hearings-cure', 'artifact': 'episode', 'type': 'opinion', 'story': 'Graczyk oversight clash', 'quote': 'The cure is not policing tweets, but transparent, adversarial public hearings on concrete deployment limits'}


def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'have a public hearing'), 'Policy recommendation, not an established outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
