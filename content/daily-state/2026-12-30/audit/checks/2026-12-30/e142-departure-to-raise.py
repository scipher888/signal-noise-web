import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e142-departure-to-raise', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'the architect behind TensorFlow, TPUs, and Gemini leaves after twenty-seven years to raise over a billion dollars for automated research and chip design'}


def check(ctx):
    return ctx.need('jeff', ctx.find('jeff', r'Automating machine learning research, ML engineering, and chip design.*\$1\.2B seed round announced Dec 2026'), 'The site supports the projects, tenure, and company round, but does not establish that fundraising motivated his departure or that he raised it personally.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
