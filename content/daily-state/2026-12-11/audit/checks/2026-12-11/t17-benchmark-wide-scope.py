import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-benchmark-wide-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'across its hundred-task CryoAnalysisBench test'}


def check(ctx):
    q = ctx.find('openai', r'On three standard specimens, Astra’s corrected half-map resolutions were within 0\.1 Å')
    if q:
        return ctx.fail('openai', q, 'The tolerance was reported for three standard specimens, not across the hundred-task benchmark.')
    return ctx.need('openai', None, 'Check the subset supporting the tolerance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
