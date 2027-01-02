import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-prompt-quoting', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses commentary', 'quote': 'Anthropic sends prompt-quoting chat titles to an anti-fraud vendor for over two years'}


def check(ctx):
    q = ctx.find('closed', r'chat titles are often.*they can also quote prompts word-for-word')
    return ctx.fail('closed', q, 'The source says some titles can quote prompts; the two-year duration is established for title sharing generally, not for prompt-quoting titles specifically.') if q else ctx.need('closed', q, 'Distinguish actual prompt-quoting uploads from the possibility.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
