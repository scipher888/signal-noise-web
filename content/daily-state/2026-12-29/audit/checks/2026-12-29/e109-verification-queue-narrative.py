import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-verification-queue-narrative', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'a lab uses those tools to file patents while leaving the creator trapped in a months-long verification queue and halting basic research prompts'}


def check(ctx):
    q = ctx.find('steinegger', r'It later clarified that the form on its page was an expression of interest, not an application')
    return ctx.fail('steinegger', q, 'A months-long wait for access is reported, but formal queue placement and deliberate trapping are not established; the filings were provisional applications.') if q else ctx.need('steinegger', None, 'Need evidence of formal queue placement and filing status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
