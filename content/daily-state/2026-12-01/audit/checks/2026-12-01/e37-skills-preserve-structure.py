import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-skills-preserve-structure', 'artifact': 'episode', 'type': 'attribution', 'story': 'Shared Skills', 'quote': 'Turning team habits into shared instruction files, called skills, preserves reporting lines while encoding local preferences'}


def check(ctx):
    q = ctx.find('mollick', r'Both skills and adding AI to the team can fit within the organization as it already exists, leaving its formal authority and reporting relationships largely intact')
    if q:
        return ctx.fail('mollick', q, 'The source says skills can fit while leaving reporting relationships largely intact, not that using them preserves reporting lines as a rule.')
    return ctx.need('mollick', None, 'Verify the scope of the reporting-line claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
