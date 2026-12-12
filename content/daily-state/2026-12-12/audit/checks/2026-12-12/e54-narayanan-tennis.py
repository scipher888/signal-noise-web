import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-narayanan-tennis', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tennis showcase', 'quote': 'Arvind Narayanan noted on X that Astra mapped a three-dimensional ball path from an AI-generated clip, yet marked a shot outside the line when it bounced inside'}


def check(ctx):
    q = ctx.find('random_walker', r'The ball actually bounced inside the line but it is shown bouncing outside')
    return ctx.need('random_walker', q, 'The X post supports the bounce discrepancy and synthetic input; the explicit 3D reconstruction description is in OpenAI’s launch post. Verify the combined attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
