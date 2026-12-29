import io
import unittest
from unittest.mock import patch
import agent


class TestSalitre(unittest.TestCase):
    def test_examples(self):
        for course, status, seats in [('foto','draft',1),('video','full',0),
                                       ('radio','review',None),('x','unknown',None)]:
            r = agent.run(course)
            self.assertEqual((r['status'], r['seats']), (status, seats))

    def test_guards(self):
        for action, expected in [('finish','incomplete'),('send','denied'),
                                 ('capacity','repeat'),([], 'denied')]:
            self.assertEqual(agent.run('foto', lambda _: action)['status'], expected)
        self.assertEqual(agent.run('foto',limit=2)['status'],'limit')

    def test_invalid(self):
        for bad in [True, -1, None, '12']:
            with patch.dict(agent.CATALOG['foto'], capacity=bad):
                self.assertEqual(agent.run('foto')['status'],'bad_data')

    @patch('agent.urlopen',side_effect=TimeoutError)
    def test_timeout(self, _):
        self.assertEqual(agent.run('foto',lambda s: agent.ollama(s,'local'))['status'],'model_error')

    @patch('agent.urlopen')
    def test_reverse(self, request):
        request.side_effect = [io.BytesIO(agent.json.dumps({'message': {
            'content':agent.json.dumps({'action':a})}}).encode())
            for a in ('confirmed','capacity','finish')]
        r = agent.run('foto', lambda s: agent.ollama(s,'local'))
        self.assertEqual(r['seats'],1)
        self.assertEqual(r['trace'][0]['action'],'confirmed')
