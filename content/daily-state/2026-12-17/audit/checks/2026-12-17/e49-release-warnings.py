import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-release-warnings', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'X summaries of whistleblower filings allege OpenAI shipped GPT-5.6 Sol and GPT-6 Astra despite misalignment warnings'}


def check(ctx):
    q = ctx.find('dummerspast39', r'Before GPT-6 Astra launched they were losing the ability to even read the model.s thoughts')
    return ctx.fail('dummerspast39', q, 'The Astra warning described is about loss of interpretability; the explicit misalignment evidence concerns Sol.') if q else ctx.need('dummerspast39', None, 'Verify the warning for each model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
