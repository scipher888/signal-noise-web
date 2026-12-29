import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-foldseek-filing-report', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Foldseek patent filings', 'quote': 'OfficeChai reports Anthropic used Foldseek under its GPL three license for provisional FRIDGE enzyme patent filings'}


def check(ctx):
    return ctx.require('steinegger', r'Anthropic used Foldseek in its work on FRIDGE, a newly described family of DNA-cutting enzymes', r'Its filings related to FRIDGE are provisional applications', r'Foldseek is released under the GPL-3\.0 licence', note='Foldseek was used in the research, not in preparing the filings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
