import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-economist-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'with economists far ahead'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Gaps in coding agent use between disciplines narrowed somewhat in the treated group, particularly between economics and sociology'), 'The explicit 72% economist result is for untreated respondents; verify the magnitude in the treated group in Figure 3.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
