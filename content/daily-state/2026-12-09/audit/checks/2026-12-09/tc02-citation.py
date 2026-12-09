import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://www.langchain.com/blog/building-persistent-agents'
ALLOWED = ['https://claude.com/blog/workload-authorization-grant', 'https://www.langchain.com/blog/building-persistent-agents', 'https://x.com/ClaudeDevs/status/2130359349377986909', 'https://x.com/hwchase17/status/2130361119625879797']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
