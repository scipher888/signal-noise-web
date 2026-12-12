import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-knowledge-overclaim', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Astra hallucinations', 'quote': 'Astra did not forget facts'}


def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra knows slightly less than GPT-6\.2 Astra but abstains less often')
    return ctx.fail('gpt2', q, 'The benchmark reports slightly less knowledge; it does not establish that knowledge was unchanged or that no facts were forgotten.') if q else ctx.need('gpt2', None, 'Verify the knowledge comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
