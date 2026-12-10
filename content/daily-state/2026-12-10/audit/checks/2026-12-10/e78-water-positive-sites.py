import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-water-positive-sites', 'artifact': 'episode', 'type': 'attribution', 'story': 'Campus commitments', 'quote': 'partner campuses in Milam County, Texas and Port Washington, Wisconsin aiming to become water positive within five years'}


def check(ctx):
    return ctx.require('openai', r'In Milam County, Texas,.*?OpenAI and SB Energy are aiming to become water positive within the first five years of operations', r'At Project Lighthouse in Port Washington, Wisconsin, Oracle and Vantage are trying to do the same', note='An aim, not a guarantee; Wisconsin is described by reference to the preceding Texas commitment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
