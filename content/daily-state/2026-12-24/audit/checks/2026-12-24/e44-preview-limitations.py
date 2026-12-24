import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-preview-limitations', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Ada showcase', 'quote': 'a company-reported preview for select partners without independent benchmarks or public access'}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product and research preview; no independent replication')
    return ctx.need('framing', q, 'The preview and lack of independent replication are stated; absence of all independent benchmarks and public access needs separate verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
