import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-update-and-delay', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'On December tenth, Anthropic updated its risk report and pushed back its next major training run'}


def check(ctx):
    q = ctx.find('anthropic', r'we’ve delayed pretraining for our next frontier model until January')
    if q and ctx.find('anthropic', r'Published\s*Dec 10, 2026') and ctx.find('anthropic', r'Today, we’re publishing two updates to that report'):
        return ctx.need('anthropic', q, 'The update is dated December 10, but the delay had already been disclosed; the date of the decision is not established.')
    return ctx.need('anthropic', q, 'Check the update date and the timing of the delay separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
