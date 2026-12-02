import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-rental-status', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'rented RTX 5090'}


def check(ctx):
    q = ctx.find('pocketrl', r'rented RTX 5090|rent(?:ed|ing) (?:a|one|an) RTX 5090')
    if q:
        return ctx.ok('pocketrl', q)
    return ctx.need('singularityhack', ctx.find('singularityhack', r'you can rent for 30 cents per hour'), 'The reply suggests a rental option; it does not establish that the reported run used a rented card.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
