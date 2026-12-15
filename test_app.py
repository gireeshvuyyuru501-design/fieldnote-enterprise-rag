import unittest,tempfile,os,json
from unittest.mock import patch
from fastapi.testclient import TestClient
tmp=tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
os.environ['FIELDNOTE_DATA']=tmp.name
import app
client=TestClient(app.app)
def fake(route,**kw):
    if route=='embed':
        return dict(embeddings=[[1.0,float('vacation' in s)] for s in kw['input']])
    return dict(message=dict(content=json.dumps(dict(source=1,quote='15 vacation days',answer='Full-time employees get 15 days.'))))
class Test(unittest.TestCase):
    def test_invalid(self):
        self.assertEqual(client.post('/upload',files={'file':('bad.pdf',b'bad')}).status_code,400)
    @patch('app.ollama',side_effect=fake)
    def test_flow(self,m):
        files={'file':('Handbook.pdf',(app.root/'Handbook.pdf').read_bytes())}
        self.assertEqual(client.post('/upload',files=files).status_code,200)
        self.assertEqual(client.post('/upload',files=files).json()['message'],'Already indexed')
        q=dict(question='How many vacation days?')
        self.assertEqual(client.post('/ask',json=q).json()['source']['page'],2)
        self.assertEqual(client.get('/state').json()['history'][0]['question'],q['question'])
        m.side_effect=lambda route,**kw: fake(route,**kw) if route=='embed' else dict(message=dict(content='{"source":1,"quote":"99 vacation days","answer":"99"}'))
        q={'question':'How many vacation days do full-time employees receive?'}
        result=client.post('/ask',json=q).json()
        print(result)
        self.assertEqual(result['source']['page'],2)
        self.assertEqual(result['answer'],'Full-time employees receive 15 vacation days per year.')
        self.assertEqual(result['mode'],'Direct PDF excerpt')
        self.assertIsNone(client.post('/ask',json={'question':'What is my annual salary?'}).json()['source'])
        for suffix in ['','e?']:
            r=client.post('/ask',json={'question':'When can I replace my laptop?'+suffix}).json()
            print(r['answer'])
            self.assertEqual(r['source']['page'],3)
            self.assertIn('36 months',r['answer'])
        self.assertIsNone(client.post('/ask',json={'question':"What is the CEO's annual salary?"}).json()['source'])
