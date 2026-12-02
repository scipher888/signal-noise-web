import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-frontier-model-research-team', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ergo', 'quote': 'Ergo, built by Amazon Frontier Model Research'}


def check(ctx):
    return ctx.require('framing', r'Hugging Face \(Amazon FMR\).*Developer-reported model card', note='The scan identifies Amazon FMR as the developer; the AWS page’s FMR-Bench name alone would not establish team authorship.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
