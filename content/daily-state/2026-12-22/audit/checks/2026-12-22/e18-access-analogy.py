import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-access-analogy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'Da7em compared its per-use-case approvals to Anthropic'}


def check(ctx):
    return ctx.require('da7_tech', r'approve every use case one by one', r'OpenAI is doing exactly what Anthropic does', note='The post paraphrases access terms; it does not establish the legal terms.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
