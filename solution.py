from unittest.mock import patch
from agent import CATALOG, run

for count, expected in [(14, ('draft', 1)), (15, ('full', 0)), (16, ('review', None))]:
    with patch.dict(CATALOG, ceramica=dict(capacity=15, confirmed=count)):
        report = run('ceramica')
        print(report)
        assert (report['status'], report['seats']) == expected
assert run('foto', lambda _: 'send')['status'] == 'denied'
