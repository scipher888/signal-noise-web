import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-gray-interview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Lab security', 'quote': "Matthew Gray at the Machine Intelligence Research Institute told TechCrunch that the easiest path is inside AI labs themselves, where clusters are already tuned for frontier models and an agent only needs an absent employee's API key"}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'TechCrunch reporting citing.*outside researchers'), 'The original interview is needed to check Gray’s affiliation, comparative judgment, and conditions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
