import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-trace-introduction', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'On December 9th, Representatives Josh Gottheimer and John Moolenaar introduced the TRACE Act as a response to foreign cyberattacks'}


def check(ctx):
    return ctx.require('impidev', r'On December 9, Representatives Josh Gottheimer, a New Jersey Democrat, and John Moolenaar, a Michigan Republican, announced the TRACE Act', r'Their press release presented it as a response to Chinese hackers using AI', note='This supports the stated rationale, not a finding about actual motives or legislative filing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
