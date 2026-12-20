import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-anthropic-standards', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Court filings', 'quote': 'Sworn court filings detailed by NPR allege Anthropic eased security standards'}


def check(ctx):
    return ctx.require('safety', r'Anthropic relaxed at least one part of its security standards.*according to one former Anthropic employee', r'revealed in a declaration by Mrinank Sharma', r'plaintiffs included sworn declarations')


if __name__ == '__main__':
    run_cli(CLAIM, check)
