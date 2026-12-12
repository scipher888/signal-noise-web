import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-flat-base-pricing', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra launch', 'quote': 'OpenAI kept base API pricing flat'}


def check(ctx):
    return ctx.require('gpt2', r'Below 272K input tokens, GPT-6\.3 Astra is priced at \$8/\$40, same as GPT-6\.2 Astra')


if __name__ == '__main__':
    run_cli(CLAIM, check)
