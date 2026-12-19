import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-partner-tests', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Live-1.2', 'quote': 'OpenAI highlights tests with Fin Voice, HubSpot, Sable, noon E-Commerce, and Be My Eyes'}


def check(ctx):
    return ctx.require('openai', r'Fin Voice noticeably more reliable', r'Staff Machine Learning Scientist, Fin', r'Software Engineer, HubSpot', r'Member of Technical Staff, Sable', r'Lead PM.*noon E-Commerce', r'Be My Eyes is an app', r'They have been testing GPT[-‑]Live[-‑]1\.2', note='The launch post highlights partner testing; this does not establish independent audits.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
